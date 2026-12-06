package de.meik.tvsteuerung

import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.security.MessageDigest
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

/** Ein Streaming-Dienst mit den Domains, die die FRITZ!Box-Sperrliste blockieren soll. */
data class Service(val id: String, val name: String, val domains: List<String>)

val SERVICES = listOf(
    Service(
        "netflix", "Netflix",
        listOf("netflix.com", "netflix.net", "nflxvideo.net", "nflximg.net", "nflximg.com", "nflxext.com", "nflxso.net"),
    ),
    Service(
        "prime", "Prime Video",
        listOf(
            "primevideo.com", "amazonvideo.com", "aiv-cdn.net", "aiv-delivery.net", "pv-cdn.net",
            "atv-ps.amazon.com", "atv-ps-eu.amazon.com", "atv-ext.amazon.com", "atv-ext-eu.amazon.com",
        ),
    ),
    Service(
        "youtube", "YouTube",
        listOf("youtube.com", "youtu.be", "googlevideo.com", "ytimg.com", "youtube-nocookie.com", "youtubei.googleapis.com"),
    ),
    Service(
        "disney", "Disney+",
        listOf("disneyplus.com", "disney-plus.net", "bamgrid.com", "dssott.com", "dssedge.com"),
    ),
)

/**
 * Bearbeitet die Sperrliste (Blacklist) der FRITZ!Box über die Weboberfläche (data.lua).
 * Inoffizielle Schnittstelle – kann sich mit FRITZ!OS-Updates ändern.
 * Die App verwaltet die Sperrliste komplett: sie enthält genau die Domains der gesperrten Dienste.
 */
class BlockList(private val host: String, private val user: String, private val password: String) {
    private val base = "http://$host"

    /** Liefert die IDs der aktuell gesperrten Dienste. */
    fun blockedServices(): Set<String> {
        val text = dataLua(login(), mapOf("page" to "kids_blacklist")).lowercase()
        return SERVICES.filter { s -> s.domains.count { text.contains(it) } >= 2 }.map { it.id }.toSet()
    }

    fun setBlocked(serviceIds: Set<String>) {
        val sid = login()
        val urls = SERVICES.filter { it.id in serviceIds }.flatMap { it.domains }.joinToString(" ")
        val answer = dataLua(
            sid,
            mapOf("page" to "kids_blacklist", "listtype" to "black", "urllist" to urls, "apply" to ""),
        )
        if (!answer.contains("\"apply\":\"ok\"") && !answer.contains("apply\":\"ok")) {
            throw FritzException("Die FRITZ!Box hat die Sperrliste nicht übernommen.")
        }
    }

    // ---------- Weboberfläche ----------

    private fun dataLua(sid: String, params: Map<String, String>): String {
        val all = linkedMapOf("xhr" to "1", "sid" to sid, "lang" to "de", "no_sidrenew" to "") + params
        val body = all.entries.joinToString("&") { (k, v) -> enc(k) + "=" + enc(v) }
        val conn = (URL("$base/data.lua").openConnection() as HttpURLConnection).apply {
            requestMethod = "POST"
            connectTimeout = 5000
            readTimeout = 15000
            doOutput = true
            setRequestProperty("Content-Type", "application/x-www-form-urlencoded")
            outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
        }
        val code = try { conn.responseCode } catch (e: Exception) {
            throw FritzException("FRITZ!Box nicht erreichbar. Bist du im WLAN zu Hause?")
        }
        val text = (if (code in 200..299) conn.inputStream else conn.errorStream)
            ?.bufferedReader(Charsets.UTF_8)?.use { it.readText() }.orEmpty()
        conn.disconnect()
        if (code == 403 || code == 303) throw FritzException("Anmeldung an der Weboberfläche abgelaufen. Bitte erneut versuchen.")
        if (code !in 200..299) throw FritzException("Weboberfläche antwortet mit Fehler $code.")
        return text
    }

    private fun login(): String {
        val first = get("/login_sid.lua?version=2&username=" + enc(user))
        val challenge = tag(first, "Challenge") ?: throw FritzException("Unerwartete Antwort der FRITZ!Box beim Login.")
        val block = tag(first, "BlockTime")?.toIntOrNull() ?: 0
        if (block > 0) throw FritzException("Zu viele Login-Versuche. Bitte $block Sekunden warten.")
        val response = if (challenge.startsWith("2$")) pbkdf2Response(challenge) else md5Response(challenge)
        val result = post("/login_sid.lua?version=2", "username=" + enc(user) + "&response=" + enc(response))
        val sid = tag(result, "SID") ?: ""
        if (sid.isBlank() || sid.all { it == '0' }) throw FritzException("Benutzername oder Passwort stimmt nicht (Weboberfläche).")
        return sid
    }

    /** Benutzernamen der FRITZ!Box (stehen ohne Anmeldung in login_sid.lua); der zuletzt genutzte zuerst. */
    fun users(): List<String> {
        val xml = get("/login_sid.lua?version=2")
        return Regex("<User(\\s[^>]*)?>([^<]*)</User>").findAll(xml)
            .sortedByDescending { it.groupValues[1].contains("last=\"1\"") }
            .map { it.groupValues[2].trim() }.filter { it.isNotBlank() && !it.contains("<") }.distinct().toList()
    }

    private fun pbkdf2Response(challenge: String): String {
        val p = challenge.split("$")
        val iter1 = p[1].toInt(); val salt1 = hex(p[2]); val iter2 = p[3].toInt(); val salt2 = p[4]
        val hash1 = pbkdf2(password.toByteArray(Charsets.UTF_8), salt1, iter1)
        val hash2 = pbkdf2(hash1, hex(salt2), iter2)
        return salt2 + "$" + hash2.joinToString("") { "%02x".format(it) }
    }

    private fun md5Response(challenge: String): String {
        val digest = MessageDigest.getInstance("MD5").digest("$challenge-$password".toByteArray(Charsets.UTF_16LE))
        return challenge + "-" + digest.joinToString("") { "%02x".format(it) }
    }

    /** PBKDF2-HMAC-SHA256 mit 32 Byte Ergebnis (ein Block), Schlüssel als rohe Bytes. */
    private fun pbkdf2(key: ByteArray, salt: ByteArray, iterations: Int): ByteArray {
        val mac = Mac.getInstance("HmacSHA256").apply { init(SecretKeySpec(key, "HmacSHA256")) }
        var u = mac.doFinal(salt + byteArrayOf(0, 0, 0, 1))
        val t = u.copyOf()
        repeat(iterations - 1) {
            u = mac.doFinal(u)
            for (i in t.indices) t[i] = (t[i].toInt() xor u[i].toInt()).toByte()
        }
        return t
    }

    private fun get(path: String): String {
        val conn = (URL(base + path).openConnection() as HttpURLConnection).apply { connectTimeout = 5000; readTimeout = 10000 }
        return try { conn.inputStream.bufferedReader().use { it.readText() } } catch (e: Exception) {
            throw FritzException("FRITZ!Box nicht erreichbar. Bist du im WLAN zu Hause?")
        } finally { conn.disconnect() }
    }

    private fun post(path: String, body: String): String {
        val conn = (URL(base + path).openConnection() as HttpURLConnection).apply {
            requestMethod = "POST"; connectTimeout = 5000; readTimeout = 10000; doOutput = true
            setRequestProperty("Content-Type", "application/x-www-form-urlencoded")
            outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
        }
        return try { conn.inputStream.bufferedReader().use { it.readText() } } finally { conn.disconnect() }
    }

    private fun tag(xml: String, t: String) = Regex("<$t>(.*?)</$t>").find(xml)?.groupValues?.get(1)
    private fun hex(s: String) = ByteArray(s.length / 2) { s.substring(it * 2, it * 2 + 2).toInt(16).toByte() }
    private fun enc(s: String) = URLEncoder.encode(s, "UTF-8")
}
