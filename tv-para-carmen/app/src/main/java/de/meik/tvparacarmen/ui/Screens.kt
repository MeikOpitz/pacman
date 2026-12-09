@file:OptIn(ExperimentalMaterial3Api::class)

package de.meik.tvparacarmen.ui

import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Favorite
import androidx.compose.material.icons.filled.FavoriteBorder
import androidx.compose.material.icons.filled.LiveTv
import androidx.compose.material.icons.filled.Notifications
import androidx.compose.material.icons.filled.NotificationsActive
import androidx.compose.material.icons.filled.NotificationsNone
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Schedule
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.AsyncImage
import de.meik.tvparacarmen.data.Channel
import de.meik.tvparacarmen.data.Genres
import de.meik.tvparacarmen.data.Programme
import de.meik.tvparacarmen.data.Reminder
import de.meik.tvparacarmen.data.StreamStatus
import de.meik.tvparacarmen.reminders.ReminderScheduler
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Date
import java.util.Locale

private enum class Tab(val label: String, val icon: ImageVector) {
    CANALES("Canales", Icons.Filled.LiveTv),
    AHORA("Programación", Icons.Filled.Schedule),
    FAVORITOS("Favoritos", Icons.Filled.Favorite),
    AVISOS("Avisos", Icons.Filled.NotificationsActive),
}

@Composable
fun CarmenApp(
    vm: AppViewModel,
    onPlay: (Channel) -> Unit,
    onReminderCreated: () -> Unit,
) {
    val state by vm.state.collectAsState()
    var tab by rememberSaveable { mutableStateOf(Tab.CANALES) }
    var sheetChannel by remember { mutableStateOf<Channel?>(null) }
    val context = LocalContext.current

    val toggleReminder: (Channel, Programme) -> Unit = { c, p ->
        if (vm.toggleReminder(c, p)) {
            onReminderCreated()
            Toast.makeText(
                context, "🔔 Te aviso ${ReminderScheduler.MINUTES_BEFORE} min antes", Toast.LENGTH_SHORT
            ).show()
        }
    }

    Scaffold(
        containerColor = MaterialTheme.colorScheme.background,
        topBar = { Header(loading = state.loading || state.epgLoading, onRefresh = { vm.load(force = true) }) },
        bottomBar = {
            NavigationBar(containerColor = Color.White) {
                Tab.entries.forEach { t ->
                    NavigationBarItem(
                        selected = tab == t,
                        onClick = { tab = t },
                        icon = { Icon(t.icon, contentDescription = t.label) },
                        label = { Text(t.label, fontSize = 11.sp, maxLines = 1) },
                        colors = NavigationBarItemDefaults.colors(
                            selectedIconColor = Color.White,
                            indicatorColor = CarmenColors.Pink,
                            selectedTextColor = CarmenColors.PinkDark,
                        ),
                    )
                }
            }
        },
    ) { padding ->
        Box(Modifier.padding(padding).fillMaxSize()) {
            when {
                state.channels.isEmpty() && state.loading -> Centered {
                    CircularProgressIndicator(color = CarmenColors.Pink)
                    Spacer(Modifier.height(12.dp))
                    Text("Cargando canales… 💕")
                }
                state.channels.isEmpty() && state.error != null -> Centered {
                    Text(state.error!!, textAlign = TextAlign.Center)
                    Spacer(Modifier.height(12.dp))
                    Button(onClick = { vm.load(force = true) }) { Text("Reintentar") }
                }
                else -> when (tab) {
                    Tab.CANALES -> ChannelsScreen(state, state.channels, onOpen = { sheetChannel = it }, onFav = vm::toggleFavorite, showFilters = true)
                    Tab.AHORA -> GuideScreen(state, onOpen = { sheetChannel = it }, onBell = toggleReminder)
                    Tab.FAVORITOS -> {
                        val favs = state.channels.filter { it.id in state.favorites }
                        if (favs.isEmpty()) Centered {
                            Text("💖", fontSize = 48.sp)
                            Text("Pulsa el corazón de un canal\npara tenerlo aquí", textAlign = TextAlign.Center)
                        } else ChannelsScreen(state, favs, onOpen = { sheetChannel = it }, onFav = vm::toggleFavorite, showFilters = false)
                    }
                    Tab.AVISOS -> RemindersScreen(state.reminders, onDelete = vm::removeReminder)
                }
            }
        }
    }

    sheetChannel?.let { ch ->
        ChannelSheet(
            state = state,
            channel = ch,
            onDismiss = { sheetChannel = null },
            onPlay = { onPlay(ch) },
            onFav = { vm.toggleFavorite(ch) },
            onBell = { p -> toggleReminder(ch, p) },
        )
    }
}

@Composable
private fun Header(loading: Boolean, onRefresh: () -> Unit) {
    Box(
        Modifier
            .fillMaxWidth()
            .background(CarmenColors.header, RoundedCornerShape(bottomStart = 28.dp, bottomEnd = 28.dp))
            .statusBarsPadding()
            .padding(start = 20.dp, end = 8.dp, top = 10.dp, bottom = 16.dp)
    ) {
        Column(Modifier.align(Alignment.CenterStart)) {
            Text("TV para mi amor 💖", color = Color.White, style = MaterialTheme.typography.headlineSmall)
            Text("Toda la tele de España, en tu mano ✨", color = Color.White.copy(alpha = 0.9f), fontSize = 13.sp)
        }
        Box(Modifier.align(Alignment.CenterEnd)) {
            if (loading) CircularProgressIndicator(color = Color.White, strokeWidth = 2.dp, modifier = Modifier.size(22.dp).padding(2.dp))
            else IconButton(onClick = onRefresh) { Icon(Icons.Filled.Refresh, "Actualizar", tint = Color.White) }
        }
    }
}

@Composable
private fun Centered(content: @Composable () -> Unit) {
    Column(
        Modifier.fillMaxSize().padding(32.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center,
    ) { content() }
}

// ---------------------------------------------------------------- Canales

@Composable
private fun ChannelsScreen(
    state: UiState,
    source: List<Channel>,
    onOpen: (Channel) -> Unit,
    onFav: (Channel) -> Unit,
    showFilters: Boolean,
) {
    var query by rememberSaveable { mutableStateOf("") }
    var ambit by rememberSaveable { mutableStateOf<String?>(null) }
    var onlyWorking by rememberSaveable { mutableStateOf(false) }

    val ambits = remember(source) { source.map { it.ambit }.distinct() }
    val q = query.trim().lowercase()
    val filtered = source.filter { c ->
        (ambit == null || c.ambit == ambit) &&
            (!onlyWorking || state.status(c) == StreamStatus.OK) &&
            (q.isEmpty() || c.name.lowercase().contains(q) ||
                state.nowOn(c)?.title?.lowercase()?.contains(q) == true)
    }
    val okCount = source.count { state.status(it) == StreamStatus.OK }

    LazyColumn(
        contentPadding = PaddingValues(start = 14.dp, end = 14.dp, top = 12.dp, bottom = 24.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        if (showFilters) {
            item { SearchField(query, { query = it }, "Busca un canal o programa…") }
            item {
                LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    item { PinkChip("🟢 Funcionan", onlyWorking) { onlyWorking = !onlyWorking } }
                    item { PinkChip("Todos", ambit == null) { ambit = null } }
                    items(ambits) { a -> PinkChip(a, ambit == a) { ambit = if (ambit == a) null else a } }
                }
            }
            item {
                Text(
                    "${filtered.size} canales · 🟢 $okCount se ven desde aquí",
                    style = MaterialTheme.typography.labelSmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
        items(filtered, key = { it.id }) { c ->
            ChannelCard(
                channel = c,
                status = state.status(c),
                now = state.nowOn(c),
                nowS = state.nowS,
                isFav = c.id in state.favorites,
                onClick = { onOpen(c) },
                onFav = { onFav(c) },
            )
        }
        if (filtered.isEmpty()) item {
            Text("Nada por aquí 🙈", Modifier.fillMaxWidth().padding(24.dp), textAlign = TextAlign.Center)
        }
    }
}

@Composable
private fun ChannelCard(
    channel: Channel,
    status: StreamStatus,
    now: Programme?,
    nowS: Long,
    isFav: Boolean,
    onClick: () -> Unit,
    onFav: () -> Unit,
) {
    Card(
        onClick = onClick,
        shape = MaterialTheme.shapes.medium,
        colors = CardDefaults.cardColors(containerColor = Color.White),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp),
    ) {
        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            Logo(channel, 56)
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text(channel.name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Row(verticalAlignment = Alignment.CenterVertically) {
                    StatusPill(status, channel.isGeoBlockedHint)
                    Spacer(Modifier.width(6.dp))
                    Text(channel.ambit, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
                }
                if (now != null) {
                    Spacer(Modifier.height(4.dp))
                    Text("Ahora: ${now.title}", fontSize = 13.sp, maxLines = 1, overflow = TextOverflow.Ellipsis)
                    LinearProgressIndicator(
                        progress = { now.progress(nowS) },
                        modifier = Modifier.fillMaxWidth().padding(top = 4.dp).height(4.dp).clip(CircleShape),
                        color = CarmenColors.Pink,
                        trackColor = CarmenColors.Blush,
                    )
                }
            }
            IconButton(onClick = onFav) {
                Icon(
                    if (isFav) Icons.Filled.Favorite else Icons.Filled.FavoriteBorder,
                    contentDescription = "Favorito",
                    tint = CarmenColors.Pink,
                )
            }
        }
    }
}

@Composable
private fun Logo(channel: Channel, sizeDp: Int) {
    Box(
        Modifier
            .size(sizeDp.dp)
            .clip(RoundedCornerShape(16.dp))
            .background(Color.White)
            .border(1.5.dp, CarmenColors.Blush, RoundedCornerShape(16.dp))
            .padding(6.dp),
        contentAlignment = Alignment.Center,
    ) {
        if (channel.logo != null) {
            AsyncImage(model = channel.logo, contentDescription = channel.name, contentScale = ContentScale.Fit, modifier = Modifier.fillMaxSize())
        } else {
            Text(channel.name.take(2).uppercase(), fontWeight = FontWeight.Bold, color = CarmenColors.Pink)
        }
    }
}

@Composable
private fun StatusPill(status: StreamStatus, geoHint: Boolean) {
    val (color, label) = when (status) {
        StreamStatus.OK -> CarmenColors.Ok to "Funciona"
        StreamStatus.BLOCKED -> CarmenColors.Blocked to "Solo en España"
        StreamStatus.WEB_ONLY -> CarmenColors.Amber to "Solo en su web"
        StreamStatus.CHECKING -> CarmenColors.Unknown to "Comprobando…"
        StreamStatus.UNKNOWN -> CarmenColors.Unknown to (if (geoHint) "¿Solo España?" else "Sin comprobar")
    }
    Row(
        Modifier.clip(CircleShape).background(color.copy(alpha = 0.12f)).padding(horizontal = 8.dp, vertical = 2.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.size(8.dp).clip(CircleShape).background(color))
        Spacer(Modifier.width(5.dp))
        Text(label, fontSize = 11.sp, color = color, fontWeight = FontWeight.SemiBold)
    }
}

@Composable
private fun SearchField(value: String, onChange: (String) -> Unit, hint: String) {
    OutlinedTextField(
        value = value,
        onValueChange = onChange,
        modifier = Modifier.fillMaxWidth(),
        placeholder = { Text(hint) },
        leadingIcon = { Icon(Icons.Filled.Search, null, tint = CarmenColors.Pink) },
        trailingIcon = {
            if (value.isNotEmpty()) IconButton(onClick = { onChange("") }) { Icon(Icons.Filled.Close, "Borrar") }
        },
        singleLine = true,
        shape = CircleShape,
        colors = OutlinedTextFieldDefaults.colors(
            focusedBorderColor = CarmenColors.Pink,
            unfocusedBorderColor = MaterialTheme.colorScheme.outline,
            focusedContainerColor = Color.White,
            unfocusedContainerColor = Color.White,
        ),
    )
}

@Composable
private fun PinkChip(label: String, selected: Boolean, onClick: () -> Unit) {
    FilterChip(
        selected = selected,
        onClick = onClick,
        label = { Text(label) },
        shape = CircleShape,
        colors = FilterChipDefaults.filterChipColors(
            containerColor = Color.White,
            selectedContainerColor = CarmenColors.Pink,
            selectedLabelColor = Color.White,
        ),
    )
}

// ---------------------------------------------------------------- Programación

private enum class When(val label: String) { AHORA("Ahora"), PRONTO("Próximas horas"), NOCHE("Esta noche 🌙"), MANANA("Mañana") }

@Composable
private fun GuideScreen(
    state: UiState,
    onOpen: (Channel) -> Unit,
    onBell: (Channel, Programme) -> Unit,
) {
    var query by rememberSaveable { mutableStateOf("") }
    var genre by rememberSaveable { mutableStateOf<String?>(null) }
    var whenSel by rememberSaveable { mutableStateOf(When.AHORA) }
    val now = state.nowS

    if (state.epg.isEmpty()) {
        Centered {
            if (state.epgLoading) {
                CircularProgressIndicator(color = CarmenColors.Pink)
                Spacer(Modifier.height(12.dp))
                Text("Cargando la programación… 📺")
            } else Text("La programación no está disponible ahora mismo 😕", textAlign = TextAlign.Center)
        }
        return
    }

    val (from, to) = remember(whenSel, now / 600) { window(whenSel, now) }
    val q = query.trim().lowercase()

    // Paare (Sender, Sendung) im gewählten Zeitfenster
    val rows: List<Pair<Channel, Programme>> = remember(state.epg, state.channels, from, to, q, genre, state.statuses) {
        state.channels.flatMap { c ->
            state.programmes(c)
                .filter { p ->
                    if (q.isNotEmpty()) p.end > now && p.title.lowercase().contains(q)
                    else if (whenSel == When.AHORA) p.isOnAir(now)
                    else p.start in from until to
                }
                .filter { genre == null || Genres.label(it.genre) == genre }
                .map { c to it }
        }.sortedWith(
            compareBy<Pair<Channel, Programme>>(
                { if (whenSel == When.AHORA && q.isEmpty()) 0L else it.second.start },
                { if (state.status(it.first) == StreamStatus.OK) 0 else 1 },
            )
        ).take(300)
    }
    val genres = remember(state.epg) {
        state.epg.values.flatten().mapNotNull { Genres.label(it.genre) }.groupingBy { it }.eachCount()
            .entries.sortedByDescending { it.value }.map { it.key }.take(12)
    }

    LazyColumn(
        contentPadding = PaddingValues(start = 14.dp, end = 14.dp, top = 12.dp, bottom = 24.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        item { SearchField(query, { query = it }, "¿Qué te apetece ver?") }
        if (q.isEmpty()) item {
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                items(When.entries) { w -> PinkChip(w.label, whenSel == w) { whenSel = w } }
            }
        }
        item {
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                item { PinkChip("Todo", genre == null) { genre = null } }
                items(genres) { g -> PinkChip(g, genre == g) { genre = if (genre == g) null else g } }
            }
        }
        items(rows, key = { "${it.first.id}|${it.second.start}" }) { (c, p) ->
            ProgrammeRow(
                channel = c, programme = p, nowS = now,
                status = state.status(c),
                hasReminder = state.hasReminder(p),
                onClick = { onOpen(c) },
                onBell = { onBell(c, p) },
            )
        }
        if (rows.isEmpty()) item {
            Text("No he encontrado nada 🙈", Modifier.fillMaxWidth().padding(24.dp), textAlign = TextAlign.Center)
        }
    }
}

private fun window(w: When, nowS: Long): Pair<Long, Long> {
    fun at(daysAhead: Int, hour: Int): Long = Calendar.getInstance().apply {
        add(Calendar.DAY_OF_YEAR, daysAhead)
        set(Calendar.HOUR_OF_DAY, hour); set(Calendar.MINUTE, 0); set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0)
    }.timeInMillis / 1000
    return when (w) {
        When.AHORA -> nowS to nowS + 1
        When.PRONTO -> nowS to nowS + 4 * 3600
        When.NOCHE -> maxOf(nowS, at(0, 20)) to at(1, 0) + 3600
        When.MANANA -> at(1, 6) to at(2, 2)
    }
}

@Composable
private fun ProgrammeRow(
    channel: Channel,
    programme: Programme,
    nowS: Long,
    status: StreamStatus,
    hasReminder: Boolean,
    onClick: () -> Unit,
    onBell: () -> Unit,
) {
    val onAir = programme.isOnAir(nowS)
    Card(
        onClick = onClick,
        shape = MaterialTheme.shapes.medium,
        colors = CardDefaults.cardColors(containerColor = Color.White),
    ) {
        Row(Modifier.padding(10.dp), verticalAlignment = Alignment.CenterVertically) {
            Logo(channel, 44)
            Spacer(Modifier.width(10.dp))
            Column(Modifier.weight(1f)) {
                Text(programme.title, style = MaterialTheme.typography.titleMedium, maxLines = 2, overflow = TextOverflow.Ellipsis)
                val genre = Genres.label(programme.genre)?.let { " · $it" }.orEmpty()
                Text(
                    "${channel.name} · ${dayTime(programme.start, nowS)}–${hm(programme.end)}$genre",
                    fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, overflow = TextOverflow.Ellipsis,
                )
                if (onAir) LinearProgressIndicator(
                    progress = { programme.progress(nowS) },
                    modifier = Modifier.fillMaxWidth().padding(top = 4.dp).height(4.dp).clip(CircleShape),
                    color = CarmenColors.Pink, trackColor = CarmenColors.Blush,
                )
                if (status == StreamStatus.BLOCKED) Text("Solo en España", fontSize = 11.sp, color = CarmenColors.Blocked)
            }
            if (!onAir) IconButton(onClick = onBell) {
                Icon(
                    if (hasReminder) Icons.Filled.NotificationsActive else Icons.Filled.NotificationsNone,
                    contentDescription = "Recordatorio",
                    tint = if (hasReminder) CarmenColors.Pink else CarmenColors.Unknown,
                )
            } else Icon(Icons.Filled.PlayArrow, null, tint = CarmenColors.Pink, modifier = Modifier.padding(10.dp))
        }
    }
}

// ---------------------------------------------------------------- Avisos

@Composable
private fun RemindersScreen(reminders: List<Reminder>, onDelete: (Reminder) -> Unit) {
    val now = System.currentTimeMillis() / 1000
    val list = reminders.filter { it.start > now - 3600 }.sortedBy { it.start }
    if (list.isEmpty()) {
        Centered {
            Text("🔔", fontSize = 48.sp)
            Text(
                "Aún no tienes avisos.\nEn «Programación» toca la campanita\ny te aviso ${ReminderScheduler.MINUTES_BEFORE} minutos antes 💕",
                textAlign = TextAlign.Center,
            )
        }
        return
    }
    LazyColumn(
        contentPadding = PaddingValues(14.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        item {
            Text("Te aviso ${ReminderScheduler.MINUTES_BEFORE} minutos antes de que empiece 💕", style = MaterialTheme.typography.labelSmall)
        }
        items(list, key = { it.key }) { r ->
            Card(shape = MaterialTheme.shapes.medium, colors = CardDefaults.cardColors(containerColor = Color.White)) {
                Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Filled.Notifications, null, tint = CarmenColors.Pink)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Text(r.title, style = MaterialTheme.typography.titleMedium)
                        Text("${r.channelName} · ${dayTime(r.start, now)}", fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    IconButton(onClick = { onDelete(r) }) { Icon(Icons.Filled.Delete, "Borrar", tint = CarmenColors.Unknown) }
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Detalle

@Composable
private fun ChannelSheet(
    state: UiState,
    channel: Channel,
    onDismiss: () -> Unit,
    onPlay: () -> Unit,
    onFav: () -> Unit,
    onBell: (Programme) -> Unit,
) {
    val sheet = rememberModalBottomSheetState(skipPartiallyExpanded = true)
    val status = state.status(channel)
    val upcoming = state.upcoming(channel)
    val isFav = channel.id in state.favorites

    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = sheet, containerColor = CarmenColors.Cream) {
        LazyColumn(
            Modifier.navigationBarsPadding(),
            contentPadding = PaddingValues(start = 18.dp, end = 18.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            item {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Logo(channel, 72)
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(channel.name, style = MaterialTheme.typography.headlineSmall)
                        Text(channel.ambit, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        Spacer(Modifier.height(4.dp))
                        StatusPill(status, channel.isGeoBlockedHint)
                    }
                    IconButton(onClick = onFav) {
                        Icon(if (isFav) Icons.Filled.Favorite else Icons.Filled.FavoriteBorder, "Favorito", tint = CarmenColors.Pink)
                    }
                }
            }
            item {
                Button(
                    onClick = onPlay,
                    modifier = Modifier.fillMaxWidth().height(54.dp),
                    shape = CircleShape,
                    colors = ButtonDefaults.buttonColors(containerColor = CarmenColors.Pink),
                ) {
                    Icon(Icons.Filled.PlayArrow, null)
                    Spacer(Modifier.width(6.dp))
                    Text(if (channel.isWebOnly) "Abrir web oficial" else if (channel.playableUrls.isEmpty()) "Ver en YouTube" else "¡Ver ahora!", fontSize = 17.sp, fontWeight = FontWeight.Bold)
                }
            }
            if (channel.isWebOnly) item {
                Text(
                    "Este canal no ofrece un directo libre: solo se ve en su web o app oficial, y normalmente solo desde España 😢. La programación y los avisos sí funcionan.",
                    fontSize = 13.sp, color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
            if (status == StreamStatus.BLOCKED) item {
                Text(
                    "Parece que este canal solo se ve desde España 😢 Puedes intentarlo igualmente.",
                    fontSize = 13.sp, color = CarmenColors.Blocked,
                )
            }
            item {
                Spacer(Modifier.height(6.dp))
                Text("Programación", style = MaterialTheme.typography.titleMedium)
            }
            if (upcoming.isEmpty()) item {
                Text("Sin datos de programación para este canal.", fontSize = 13.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            items(upcoming.take(40), key = { it.key }) { p ->
                val onAir = p.isOnAir(state.nowS)
                Row(
                    Modifier
                        .fillMaxWidth()
                        .clip(MaterialTheme.shapes.small)
                        .background(if (onAir) CarmenColors.Blush else Color.White)
                        .clickable(enabled = !onAir) { onBell(p) }
                        .padding(10.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Text(
                        if (onAir) "AHORA" else dayTime(p.start, state.nowS),
                        modifier = Modifier.width(78.dp),
                        fontWeight = FontWeight.Bold,
                        fontSize = 12.sp,
                        color = if (onAir) CarmenColors.Pink else MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    Column(Modifier.weight(1f)) {
                        Text(p.title, fontWeight = FontWeight.SemiBold, maxLines = 2, overflow = TextOverflow.Ellipsis)
                        Genres.label(p.genre)?.let { Text(it, fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                    }
                    if (!onAir) Icon(
                        if (state.hasReminder(p)) Icons.Filled.NotificationsActive else Icons.Filled.NotificationsNone,
                        contentDescription = "Recordatorio",
                        tint = if (state.hasReminder(p)) CarmenColors.Pink else CarmenColors.Unknown,
                    )
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Zeit-Helfer

private val es = Locale("es", "ES")

private fun hm(s: Long): String = SimpleDateFormat("HH:mm", es).format(Date(s * 1000))

/** "21:30", "mañana 21:30" oder "sáb 21:30" */
private fun dayTime(s: Long, nowS: Long): String {
    val day = Calendar.getInstance().apply { timeInMillis = s * 1000 }.get(Calendar.DAY_OF_YEAR)
    val today = Calendar.getInstance().apply { timeInMillis = nowS * 1000 }.get(Calendar.DAY_OF_YEAR)
    return when (day - today) {
        0 -> hm(s)
        1 -> "mañana ${hm(s)}"
        else -> SimpleDateFormat("EEE HH:mm", es).format(Date(s * 1000))
    }
}
