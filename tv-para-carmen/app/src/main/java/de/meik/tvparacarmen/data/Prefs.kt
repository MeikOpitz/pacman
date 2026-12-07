package de.meik.tvparacarmen.data

import android.content.Context
import com.google.gson.Gson
import com.google.gson.reflect.TypeToken

/** Lokale Einstellungen: Favoriten, Erinnerungen, zuletzt bekannter Sender-Status. */
class Prefs(context: Context) {
    private val sp = context.getSharedPreferences("carmen", Context.MODE_PRIVATE)
    private val gson = Gson()

    var favorites: Set<String>
        get() = sp.getStringSet("favorites", emptySet())!!.toSet()
        set(value) = sp.edit().putStringSet("favorites", value).apply()

    var reminders: List<Reminder>
        get() {
            val json = sp.getString("reminders", null) ?: return emptyList()
            val type = object : TypeToken<List<Reminder>>() {}.type
            return runCatching { gson.fromJson<List<Reminder>>(json, type) }.getOrNull() ?: emptyList()
        }
        set(value) = sp.edit().putString("reminders", gson.toJson(value)).apply()

    var statuses: Map<String, StreamStatus>
        get() = sp.getStringSet("statuses", emptySet())!!.mapNotNull { entry ->
            val i = entry.lastIndexOf('=')
            if (i <= 0) return@mapNotNull null
            val st = runCatching { StreamStatus.valueOf(entry.substring(i + 1)) }.getOrNull()
                ?: return@mapNotNull null
            entry.substring(0, i) to st
        }.toMap()
        set(value) = sp.edit().putStringSet(
            "statuses",
            value.filterValues { it == StreamStatus.OK || it == StreamStatus.BLOCKED }
                .map { "${it.key}=${it.value.name}" }.toSet()
        ).apply()

    fun markStatus(channelId: String, status: StreamStatus) {
        statuses = statuses + (channelId to status)
    }
}
