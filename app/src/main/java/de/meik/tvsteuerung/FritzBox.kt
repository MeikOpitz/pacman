package de.meik.tvsteuerung

import java.io.IOException
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest
import java.security.SecureRandom

/** Ein Gerät aus dem Heimnetz der FRITZ!Box. */
data class Device(val name: String, val mac: String, val ip: String, val active: Boolean)

class FritzException(message: String) : IOException(message)

/**
 * Spricht die offizielle TR-064-Schnittstelle der FRITZ!Box an (Port 49000, Digest-Login).
 * Genutzt werden nur dokumentierte AVM-Aktionen:
 *  - Hosts:1                 → Geräteliste
 *  - X_AVM-DE_HostFilter:1   → Internetzugang eines Geräts sperren / freigeben
 */
class FritzBox(
    private val host: String,
    private val user: String,
    private val password: String,
) {
    private val base = "http://$host:49000"

    // Digest-Zustand wird wiederverwendet, damit nicht jede Anfrage zweimal laufen muss
    private var realm: String? = null
    private var nonce: String? = null
    private var qop: String? = null
    private var opaque: String? = null
    private var nc = 0

    private companion object {
        const val HOSTS = "urn:dslforum-org:service:Hosts:1"
        const val HOSTS_URL = "/upnp/control/hosts"
        const val FILTER = "urn:dslforum-org:service:X_AVM-DE_HostFilter:1"
        const val FILTER_URL = "/upnp/control/x_hostfilter"
    }

    // ---------- Öffentliche Funktionen ----------

    fun devices(): List<Device> {
        val list = try {
            val path = soap(HOSTS_URL, HOSTS, "X_AVM-DE_GetHostListPath")["NewX_AVM-DE_HostListPath"]
            if (path.isNullOrBlank()) null else parseHostList(get(path))
        } catch (e: FritzException) {
            if (e.message?.contains("Passwort") == true) throw e
            null
        }
        val result = list ?: run {
            val count = soap(HOSTS_URL, HOSTS, "GetHostNumberOfEntries")["NewHostNumberOfEntries"]?.toIntOrNull() ?: 0
            (0 until count).mapNotNull { i ->
                val r = soap(HOSTS_URL, HOSTS, "GetGenericHostEntry", mapOf("NewIndex" to i.toString()))
                val mac = r["NewMACAddress"].orEmpty()
                if (mac.isBlank()) null else Device(
                    name = r["NewHostName"].orEmpty().ifBlank { mac },
                    mac = mac,
                    ip = r["NewIPAddress"].orEmpty(),
                    active = r["NewActive"] == "1",
                )
            }
        }
        return result.sortedWith(compareByDescending<Device> { it.active }.thenBy { it.name.lowercase() })
    }

    /** Aktuelle IP eines Geräts anhand der MAC-Adresse (IP kann sich ändern). */
    fun ipOf(mac: String): String {
        val r = soap(HOSTS_URL, HOSTS, "GetSpecificHostEntry", mapOf("NewMACAddress" to mac))
        val ip = r["NewIPAddress"].orEmpty()
        if (ip.isBlank()) throw FritzException("Die FRITZ!Box kennt für den Fernseher gerade keine IP-Adresse. Ist er eingeschaltet?")
        return ip
    }

    /** true = Internet gesperrt */
    fun isBlocked(mac: String): Boolean {
        val r = soap(FILTER_URL, FILTER, "GetWANAccessByIP", mapOf("NewIPv4Address" to ipOf(mac)))
        return r["NewDisallow"] == "1" || r["NewWANAccess"] == "denied"
    }

    fun setBlocked(mac: String, blocked: Boolean) {
        soap(
            FILTER_URL, FILTER, "DisallowWANAccessByIP",
            mapOf("NewIPv4Address" to ipOf(mac), "NewDisallow" to if (blocked) "1" else "0"),
        )
    }

    // ---------- SOAP & Digest ----------

    private fun soap(path: String, service: String, action: String, args: Map<String, String> = emptyMap()): Map<String, String> {
        val body = buildString {
            append("<?xml version=\"1.0\" encoding=\"utf-8\"?>")
            append("<s:Envelope xmlns:s=\"http://schemas.xmlsoap.org/soap/envelope/\" s:encodingStyle=\"http://schemas.xmlsoap.org/soap/encoding/\">")
            append("<s:Body><u:$action xmlns:u=\"$service\">")
            args.forEach { (k, v) -> append("<$k>${xmlEscape(v)}</$k>") }
            append("</u:$action></s:Body></s:Envelope>")
        }
        val text = request("POST", path, body, mapOf(
            "Content-Type" to "text/xml; charset=\"utf-8\"",
            "SOAPACTION" to "\"$service#$action\"",
        ))
        if (text.contains("<s:Fault>") || text.contains("Fault>")) {
            val desc = Regex("<errorDescription>(.*?)</errorDescription>").find(text)?.groupValues?.get(1)
            throw FritzException("Die FRITZ!Box hat die Aktion abgelehnt ($action: ${desc ?: "unbekannter Fehler"}).")
        }
        return Regex("<(New[\\w-]+)>(.*?)</\\1>", RegexOption.DOT_MATCHES_ALL)
            .findAll(text).associate { it.groupValues[1] to xmlUnescape(it.groupValues[2]) }
    }

    private fun get(path: String): String = request("GET", path, null, emptyMap())

    private fun request(method: String, path: String, body: String?, headers: Map<String, String>): String {
        for (attempt in 0..1) {
            val conn = (URL(base + path).openConnection() as HttpURLConnection).apply {
                requestMethod = method
                connectTimeout = 5000
                readTimeout = 10000
                headers.forEach { (k, v) -> setRequestProperty(k, v) }
                authHeader(method, path)?.let { setRequestProperty("Authorization", it) }
                if (body != null) {
                    doOutput = true
                    outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
                }
            }
            val code = try {
                conn.responseCode
            } catch (e: IOException) {
                throw FritzException("FRITZ!Box nicht erreichbar. Bist du im WLAN zu Hause?")
            }
            if (code == 401) {
                val challenge = conn.getHeaderField("WWW-Authenticate").orEmpty()
                conn.disconnect()
                if (attempt == 0 && challenge.startsWith("Digest", ignoreCase = true)) {
                    parseChallenge(challenge)
                    continue
                }
                throw FritzException("Benutzername oder Passwort stimmt nicht.")
            }
            val stream = if (code in 200..299) conn.inputStream else conn.errorStream
            val text = stream?.bufferedReader(Charsets.UTF_8)?.use { it.readText() }.orEmpty()
            conn.disconnect()
            if (code !in 200..299 && !text.contains("Fault")) {
                throw FritzException("FRITZ!Box antwortet mit Fehler $code. Ist unter Heimnetz › Netzwerk › Netzwerkeinstellungen „Zugriff für Anwendungen zulassen“ aktiv?")
            }
            return text
        }
        throw FritzException("Anmeldung an der FRITZ!Box fehlgeschlagen.")
    }

    private fun parseChallenge(header: String) {
        fun part(key: String) = Regex("$key=\"?([^\",]*)\"?", RegexOption.IGNORE_CASE).find(header)?.groupValues?.get(1)
        realm = part("realm")
        nonce = part("nonce")
        qop = part("qop")?.split(",")?.map { it.trim() }?.firstOrNull { it == "auth" } ?: part("qop")
        opaque = part("opaque")
        nc = 0
    }

    private fun authHeader(method: String, uri: String): String? {
        val r = realm ?: return null
        val n = nonce ?: return null
        val ha1 = md5("$user:$r:$password")
        val ha2 = md5("$method:$uri")
        nc++
        val ncHex = "%08x".format(nc)
        val cnonce = ByteArray(8).also { SecureRandom().nextBytes(it) }.joinToString("") { "%02x".format(it) }
        val response = if (qop != null) md5("$ha1:$n:$ncHex:$cnonce:$qop:$ha2") else md5("$ha1:$n:$ha2")
        return buildString {
            append("Digest username=\"$user\", realm=\"$r\", nonce=\"$n\", uri=\"$uri\", response=\"$response\"")
            if (qop != null) append(", qop=$qop, nc=$ncHex, cnonce=\"$cnonce\"")
            opaque?.let { append(", opaque=\"$it\"") }
        }
    }

    private fun parseHostList(xml: String): List<Device> =
        Regex("<Item>(.*?)</Item>", RegexOption.DOT_MATCHES_ALL).findAll(xml).mapNotNull { m ->
            val item = m.groupValues[1]
            fun tag(t: String) = Regex("<$t>(.*?)</$t>").find(item)?.groupValues?.get(1).orEmpty()
            val mac = tag("MACAddress")
            if (mac.isBlank()) null else Device(
                name = xmlUnescape(tag("HostName")).ifBlank { mac },
                mac = mac,
                ip = tag("IPAddress"),
                active = tag("Active") == "1",
            )
        }.toList()

    private fun md5(s: String) = MessageDigest.getInstance("MD5").digest(s.toByteArray(Charsets.UTF_8))
        .joinToString("") { "%02x".format(it) }

    private fun xmlEscape(s: String) = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    private fun xmlUnescape(s: String) = s.replace("&lt;", "<").replace("&gt;", ">")
        .replace("&quot;", "\"").replace("&apos;", "'").replace("&amp;", "&")
}
