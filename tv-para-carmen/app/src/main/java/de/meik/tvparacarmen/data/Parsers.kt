package de.meik.tvparacarmen.data

import com.google.gson.JsonArray
import com.google.gson.JsonElement
import com.google.gson.JsonObject
import com.google.gson.JsonParser
import com.google.gson.stream.JsonReader
import com.google.gson.stream.JsonToken
import java.io.Reader

/** Liest die TDTChannels-Senderliste (tv.json) – nur Spanien. */
object ChannelParser {

    fun parse(reader: Reader, country: String = "Spain"): List<Channel> {
        val root = JsonParser.parseReader(reader).asJsonObject
        val countries = root.arr("countries") ?: return emptyList()
        val result = LinkedHashMap<String, Channel>()
        for (c in countries) {
            val co = c.obj() ?: continue
            if (co.str("name") != country) continue
            for (a in co.arr("ambits") ?: continue) {
                val ao = a.obj() ?: continue
                val ambit = ao.str("name") ?: continue
                for (ch in ao.arr("channels") ?: continue) {
                    val cho = ch.obj() ?: continue
                    val name = cho.str("name")?.trim().orEmpty()
                    if (name.isEmpty() || result.containsKey(name)) continue
                    val options = (cho.arr("options") ?: JsonArray()).mapNotNull { o ->
                        val oo = o.obj() ?: return@mapNotNull null
                        val url = oo.str("url") ?: return@mapNotNull null
                        StreamOption(
                            format = oo.str("format")?.lowercase() ?: "m3u8",
                            url = url,
                            geo = oo.str("geo2"),
                            res = oo.str("res"),
                        )
                    }
                    if (options.isEmpty() && cho.str("web") == null) continue
                    result[name] = Channel(
                        name = name,
                        ambit = ambit,
                        logo = cho.str("logo"),
                        web = cho.str("web"),
                        epgId = cho.str("epg_id"),
                        options = options,
                        tags = (cho.arr("extra_info") ?: JsonArray()).mapNotNull { it.strOrNull() },
                        referer = cho.str("referer"),
                    )
                }
            }
        }
        return result.values.toList()
    }

    private fun JsonElement.obj(): JsonObject? = if (isJsonObject) asJsonObject else null
    private fun JsonElement.strOrNull(): String? =
        if (isJsonPrimitive) asString else null
    private fun JsonObject.arr(k: String): JsonArray? =
        get(k)?.takeIf { it.isJsonArray }?.asJsonArray
    private fun JsonObject.str(k: String): String? =
        get(k)?.takeIf { it.isJsonPrimitive }?.asString?.takeIf { it.isNotBlank() }
}

/**
 * Liest den Programmführer (epg/TV.json) streamend – die Datei ist mehrere MB groß.
 * Format: [ {"name": "La1.TV", "events": [ {"hi":start,"hf":ende,"t":titel,"d":..,"g":..,"c":..} ] } ]
 */
object EpgParser {

    fun parse(
        reader: Reader,
        fromS: Long,
        toS: Long,
        wantedIds: Set<String>? = null,
    ): Map<String, List<Programme>> {
        val out = HashMap<String, List<Programme>>()
        JsonReader(reader).use { jr ->
            jr.beginArray()
            while (jr.hasNext()) {
                var id: String? = null
                val events = ArrayList<RawEvent>()
                jr.beginObject()
                while (jr.hasNext()) {
                    when (jr.nextName()) {
                        "name" -> id = jr.nextStringOrNull()
                        "events" -> {
                            if (jr.peek() == JsonToken.NULL) { jr.nextNull(); continue }
                            jr.beginArray()
                            while (jr.hasNext()) readEvent(jr)?.let { events += it }
                            jr.endArray()
                        }
                        else -> jr.skipValue()
                    }
                }
                jr.endObject()
                val cid = id ?: continue
                if (wantedIds != null && cid !in wantedIds) continue
                val list = events
                    .filter { it.end > fromS && it.start < toS && it.end > it.start }
                    .sortedBy { it.start }
                    .map { Programme(cid, it.start, it.end, it.title, it.desc, it.genre, it.cover) }
                if (list.isNotEmpty()) out[cid] = list
            }
            jr.endArray()
        }
        return out
    }

    private class RawEvent(
        val start: Long, val end: Long, val title: String,
        val desc: String?, val genre: String?, val cover: String?,
    )

    private fun readEvent(jr: JsonReader): RawEvent? {
        if (jr.peek() != JsonToken.BEGIN_OBJECT) { jr.skipValue(); return null }
        var hi = 0L; var hf = 0L
        var t: String? = null; var d: String? = null; var g: String? = null; var c: String? = null
        jr.beginObject()
        while (jr.hasNext()) {
            when (jr.nextName()) {
                "hi" -> hi = jr.nextLongOrZero()
                "hf" -> hf = jr.nextLongOrZero()
                "t" -> t = jr.nextStringOrNull()
                "d" -> d = jr.nextStringOrNull()
                "g" -> g = jr.nextStringOrNull()
                "c" -> c = jr.nextStringOrNull()
                else -> jr.skipValue()
            }
        }
        jr.endObject()
        val title = t?.trim().orEmpty()
        if (title.isEmpty() || hi == 0L) return null
        return RawEvent(hi, hf, title, d?.takeIf { it.isNotBlank() }, g, c)
    }

    private fun JsonReader.nextStringOrNull(): String? =
        if (peek() == JsonToken.NULL) { nextNull(); null } else nextString()

    private fun JsonReader.nextLongOrZero(): Long = when (peek()) {
        JsonToken.NUMBER -> nextLong()
        JsonToken.STRING -> nextString().toLongOrNull() ?: 0L
        else -> { skipValue(); 0L }
    }
}
