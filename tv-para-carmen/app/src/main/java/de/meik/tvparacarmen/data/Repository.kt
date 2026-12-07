package de.meik.tvparacarmen.data

import android.content.Context
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import java.net.HttpURLConnection
import java.net.URL

/**
 * Lädt Senderliste und Programmführer von TDTChannels (offizielle Signale der Sender,
 * Community-gepflegt) und hält eine lokale Kopie für den Offline-Start.
 */
class Repository(private val context: Context) {

    companion object {
        const val CHANNELS_URL = "https://www.tdtchannels.com/lists/tv.json"
        const val EPG_URL = "https://www.tdtchannels.com/epg/TV.json"
        private const val CHANNELS_MAX_AGE_MS = 12 * 60 * 60 * 1000L
        private const val EPG_MAX_AGE_MS = 4 * 60 * 60 * 1000L
        const val USER_AGENT = "Mozilla/5.0 (Linux; Android 14) TVparaCarmen/1.0"
    }

    private val channelsFile get() = File(context.filesDir, "tv.json")
    private val epgFile get() = File(context.filesDir, "epg.json")

    suspend fun loadChannels(force: Boolean = false): List<Channel> = withContext(Dispatchers.IO) {
        refreshIfNeeded(CHANNELS_URL, channelsFile, CHANNELS_MAX_AGE_MS, force)
        if (!channelsFile.exists()) throw IllegalStateException("Sin conexión y sin lista guardada")
        channelsFile.bufferedReader().use { ChannelParser.parse(it) }
    }

    suspend fun loadEpg(wantedIds: Set<String>, force: Boolean = false): Map<String, List<Programme>> =
        withContext(Dispatchers.IO) {
            refreshIfNeeded(EPG_URL, epgFile, EPG_MAX_AGE_MS, force)
            if (!epgFile.exists()) return@withContext emptyMap()
            val now = System.currentTimeMillis() / 1000
            epgFile.bufferedReader().use {
                EpgParser.parse(it, fromS = now - 3 * 3600, toS = now + 48 * 3600, wantedIds = wantedIds)
            }
        }

    private fun refreshIfNeeded(url: String, target: File, maxAgeMs: Long, force: Boolean) {
        val fresh = target.exists() && System.currentTimeMillis() - target.lastModified() < maxAgeMs
        if (fresh && !force) return
        runCatching { download(url, target) }
        // Fehler beim Laden → alte Kopie weiterverwenden
    }

    private fun download(url: String, target: File) {
        val conn = (URL(url).openConnection() as HttpURLConnection).apply {
            connectTimeout = 15_000
            readTimeout = 30_000
            setRequestProperty("User-Agent", USER_AGENT)
        }
        try {
            if (conn.responseCode !in 200..299) error("HTTP ${conn.responseCode}")
            val tmp = File(target.parentFile, target.name + ".tmp")
            conn.inputStream.use { input -> tmp.outputStream().use { input.copyTo(it) } }
            if (tmp.length() < 100) { tmp.delete(); error("Archivo vacío") }
            tmp.renameTo(target)
        } finally {
            conn.disconnect()
        }
    }
}
