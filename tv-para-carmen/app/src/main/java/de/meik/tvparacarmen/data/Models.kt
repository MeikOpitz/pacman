package de.meik.tvparacarmen.data

data class StreamOption(
    val format: String,
    val url: String,
    val geo: String?,
    val res: String?,
)

data class Channel(
    val name: String,
    val ambit: String,
    val logo: String?,
    val web: String?,
    val epgId: String?,
    val options: List<StreamOption>,
    val tags: List<String>,
    val referer: String?,
) {
    /** Eindeutige ID = Sendername */
    val id: String get() = name

    /** Laut Senderliste nur in Spanien verfügbar */
    val isGeoBlockedHint: Boolean get() = "GEO" in tags

    /** Direkt abspielbare Streams (HLS / Direkt-Stream) */
    val playableUrls: List<String>
        get() = options.filter { it.format == "m3u8" || it.format == "stream" }.map { it.url }

    val youtubeUrl: String? get() = options.firstOrNull { it.format == "youtube" }?.url

    /** Kein freier Stream in der Liste – nur über die offizielle Seite/App des Senders (z. B. Antena 3, Telecinco) */
    val isWebOnly: Boolean get() = playableUrls.isEmpty() && youtubeUrl == null
}

enum class StreamStatus { UNKNOWN, CHECKING, OK, BLOCKED, WEB_ONLY }

data class Programme(
    val epgId: String,
    val start: Long, // Unix-Sekunden
    val end: Long,
    val title: String,
    val description: String?,
    val genre: String?,
    val cover: String?,
) {
    val key: String get() = "$epgId|$start"
    fun isOnAir(nowS: Long) = nowS in start until end
    fun progress(nowS: Long): Float =
        if (end <= start) 0f else ((nowS - start).toFloat() / (end - start)).coerceIn(0f, 1f)
}

data class Reminder(
    val key: String,
    val channelName: String,
    val title: String,
    val start: Long,
)

/** Genre-Codes aus dem Programmführer → spanische Anzeige */
object Genres {
    private val names = mapOf(
        "NEWS" to "Noticias",
        "SERIES" to "Series",
        "FILM" to "Cine",
        "MOVIE" to "Cine",
        "SPORTS" to "Deportes",
        "ENTERTAINMENT" to "Entretenimiento",
        "DOCUMENTARY" to "Documentales",
        "CULTURE" to "Cultura",
        "MUSIC" to "Música",
        "KIDS" to "Infantil",
        "CHILDREN" to "Infantil",
    )

    fun label(code: String?): String? {
        if (code.isNullOrBlank()) return null
        return names[code.uppercase()]
            ?: code.lowercase().replaceFirstChar { it.uppercase() }
    }
}
