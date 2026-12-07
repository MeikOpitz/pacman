package de.meik.tvparacarmen.ui

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import de.meik.tvparacarmen.data.Channel
import de.meik.tvparacarmen.data.Prefs
import de.meik.tvparacarmen.data.Programme
import de.meik.tvparacarmen.data.Reminder
import de.meik.tvparacarmen.data.Repository
import de.meik.tvparacarmen.data.StreamChecker
import de.meik.tvparacarmen.data.StreamStatus
import de.meik.tvparacarmen.reminders.ReminderScheduler
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Semaphore
import kotlinx.coroutines.sync.withPermit

data class UiState(
    val loading: Boolean = true,
    val error: String? = null,
    val channels: List<Channel> = emptyList(),
    val statuses: Map<String, StreamStatus> = emptyMap(),
    val epg: Map<String, List<Programme>> = emptyMap(),
    val epgLoading: Boolean = false,
    val favorites: Set<String> = emptySet(),
    val reminders: List<Reminder> = emptyList(),
    val nowS: Long = System.currentTimeMillis() / 1000,
) {
    fun status(c: Channel): StreamStatus = statuses[c.id] ?: StreamStatus.UNKNOWN
    fun programmes(c: Channel): List<Programme> = c.epgId?.let { epg[it] }.orEmpty()
    fun nowOn(c: Channel): Programme? = programmes(c).firstOrNull { it.isOnAir(nowS) }
    fun upcoming(c: Channel): List<Programme> = programmes(c).filter { it.end > nowS }
    fun hasReminder(p: Programme) = reminders.any { it.key == p.key }
    fun channelByEpg(epgId: String): Channel? = channels.firstOrNull { it.epgId == epgId }
}

class AppViewModel(app: Application) : AndroidViewModel(app) {

    private val repo = Repository(app)
    private val prefs = Prefs(app)

    private val _state = MutableStateFlow(
        UiState(
            favorites = prefs.favorites,
            reminders = prefs.reminders,
            statuses = prefs.statuses,
        )
    )
    val state: StateFlow<UiState> = _state.asStateFlow()

    private var checkJob: Job? = null

    init {
        load(force = false)
        // Uhr für "läuft gerade" / Fortschrittsbalken
        viewModelScope.launch {
            while (true) {
                delay(30_000)
                _state.update { it.copy(nowS = System.currentTimeMillis() / 1000) }
            }
        }
    }

    fun load(force: Boolean) {
        viewModelScope.launch {
            _state.update { it.copy(loading = true, error = null) }
            try {
                val channels = repo.loadChannels(force)
                _state.update { it.copy(channels = channels, loading = false) }
                checkAll(channels)
                loadEpg(channels, force)
            } catch (e: Exception) {
                _state.update {
                    it.copy(loading = false, error = "No se pudo cargar la lista de canales. ¿Hay internet? 🙈")
                }
            }
        }
    }

    private fun loadEpg(channels: List<Channel>, force: Boolean) {
        viewModelScope.launch {
            _state.update { it.copy(epgLoading = true) }
            val ids = channels.mapNotNull { it.epgId }.toSet()
            val epg = runCatching { repo.loadEpg(ids, force) }.getOrDefault(emptyMap())
            _state.update {
                it.copy(
                    epg = if (epg.isEmpty()) it.epg else epg,
                    epgLoading = false,
                    nowS = System.currentTimeMillis() / 1000,
                )
            }
        }
    }

    /** Ampel: alle Sender parallel (max. 6 gleichzeitig) prüfen */
    private fun checkAll(channels: List<Channel>) {
        checkJob?.cancel()
        checkJob = viewModelScope.launch {
            val sem = Semaphore(6)
            // Favoriten zuerst prüfen
            val favs = _state.value.favorites
            channels.sortedByDescending { it.id in favs }.map { ch ->
                launch {
                    sem.withPermit {
                        if (_state.value.statuses[ch.id] == null) setStatus(ch.id, StreamStatus.CHECKING)
                        val st = StreamChecker.check(ch)
                        setStatus(ch.id, st)
                    }
                }
            }
        }
    }

    private fun setStatus(id: String, st: StreamStatus) {
        _state.update { it.copy(statuses = it.statuses + (id to st)) }
        if (st == StreamStatus.OK || st == StreamStatus.BLOCKED) prefs.markStatus(id, st)
    }

    /** Nach Rückkehr aus dem Player: dort festgestellten Status übernehmen */
    fun syncStatusesFromPlayer() {
        val saved = prefs.statuses
        _state.update { it.copy(statuses = it.statuses + saved) }
    }

    fun toggleFavorite(c: Channel) {
        val favs = _state.value.favorites.let { if (c.id in it) it - c.id else it + c.id }
        prefs.favorites = favs
        _state.update { it.copy(favorites = favs) }
    }

    /** @return true wenn jetzt eine Erinnerung aktiv ist */
    fun toggleReminder(c: Channel, p: Programme): Boolean {
        val ctx = getApplication<Application>()
        val current = _state.value.reminders
        val existing = current.firstOrNull { it.key == p.key }
        val updated = if (existing != null) {
            ReminderScheduler.cancel(ctx, existing)
            current - existing
        } else {
            val r = Reminder(p.key, c.name, p.title, p.start)
            ReminderScheduler.schedule(ctx, r)
            current + r
        }
        prefs.reminders = updated
        _state.update { it.copy(reminders = updated) }
        return existing == null
    }

    fun removeReminder(r: Reminder) {
        ReminderScheduler.cancel(getApplication(), r)
        val updated = _state.value.reminders - r
        prefs.reminders = updated
        _state.update { it.copy(reminders = updated) }
    }
}
