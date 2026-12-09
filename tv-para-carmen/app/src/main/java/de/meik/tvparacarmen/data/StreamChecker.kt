package de.meik.tvparacarmen.data

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.net.HttpURLConnection
import java.net.URL

/**
 * Prüft direkt vom Handy (also mit der echten IP), ob ein Sender erreichbar ist.
 * Ein HLS-Stream gilt als OK, wenn die Playlist mit #EXTM3U antwortet.
 */
object StreamChecker {

    suspend fun check(channel: Channel): StreamStatus = withContext(Dispatchers.IO) {
        val urls = channel.playableUrls
        if (urls.isEmpty()) {
            // Nur YouTube/Web: können wir nicht vorab prüfen, i. d. R. international verfügbar
            return@withContext if (channel.youtubeUrl != null) StreamStatus.OK else StreamStatus.WEB_ONLY
        }
        for (url in urls) {
            if (probe(url, channel.referer)) return@withContext StreamStatus.OK
        }
        StreamStatus.BLOCKED
    }

    private fun probe(url: String, referer: String?): Boolean = runCatching {
        val conn = (URL(url).openConnection() as HttpURLConnection).apply {
            connectTimeout = 7_000
            readTimeout = 7_000
            instanceFollowRedirects = true
            setRequestProperty("User-Agent", Repository.USER_AGENT)
            if (referer != null) setRequestProperty("Referer", referer)
        }
        try {
            if (conn.responseCode !in 200..299) return@runCatching false
            val buf = ByteArray(512)
            val n = conn.inputStream.use { it.read(buf) }
            if (n <= 0) return@runCatching false
            val head = String(buf, 0, n, Charsets.UTF_8)
            // HLS-Playlist oder direkter Videostream
            head.contains("#EXTM3U") || !head.trimStart().startsWith("<")
        } finally {
            conn.disconnect()
        }
    }.getOrDefault(false)
}
