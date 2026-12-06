package de.meik.tvsteuerung

import android.Manifest
import android.os.Build
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.compose.LifecycleResumeEffect
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent { TvTheme { App() } }
    }
}

private enum class Screen { Login, Pick, Main }

@Composable
private fun App() {
    val ctx = LocalContext.current
    val store = remember { Store(ctx.applicationContext) }
    var screen by remember {
        mutableStateOf(
            when {
                !store.hasLogin -> Screen.Login
                !store.hasDevice -> Screen.Pick
                else -> Screen.Main
            }
        )
    }
    Box(
        Modifier
            .fillMaxSize()
            .background(Brush.verticalGradient(listOf(Palette.Blush, Palette.Cream, Palette.Cream)))
            .safeDrawingPadding()
            .imePadding()
    ) {
        when (screen) {
            Screen.Login -> LoginScreen(store) { screen = Screen.Pick }
            Screen.Pick -> PickScreen(store, onBack = { screen = Screen.Login }) { screen = Screen.Main }
            Screen.Main -> MainScreen(store, onSettings = { screen = Screen.Pick }, onLogout = {
                TimerReceiver.cancel(ctx)
                store.logout()
                screen = Screen.Login
            })
        }
    }
}

// ---------------------------------------------------------------- Bausteine

@Composable
private fun Card(modifier: Modifier = Modifier, content: @Composable () -> Unit) {
    Box(
        modifier
            .fillMaxWidth()
            .background(Color.White.copy(alpha = 0.92f), RoundedCornerShape(28.dp))
            .border(1.dp, Palette.Rose.copy(alpha = 0.6f), RoundedCornerShape(28.dp))
            .padding(20.dp)
    ) { content() }
}

@Composable
private fun Title(text: String, sub: String? = null) {
    Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.fillMaxWidth()) {
        Text(text, fontSize = 28.sp, fontWeight = FontWeight.SemiBold, fontFamily = FontFamily.Serif, color = Palette.Ink)
        if (sub != null) {
            Spacer(Modifier.height(6.dp))
            Text(sub, fontSize = 15.sp, color = Palette.InkSoft, textAlign = TextAlign.Center)
        }
    }
}

@Composable
private fun PrimaryButton(text: String, enabled: Boolean = true, color: Color = Palette.Ink, onClick: () -> Unit) {
    Button(
        onClick = onClick, enabled = enabled,
        shape = RoundedCornerShape(20.dp),
        colors = ButtonDefaults.buttonColors(containerColor = color, contentColor = Palette.Cream),
        modifier = Modifier.fillMaxWidth().height(60.dp),
    ) { Text(text, fontSize = 18.sp, fontWeight = FontWeight.Medium) }
}

@Composable
private fun ErrorText(text: String?) {
    if (text != null) {
        Spacer(Modifier.height(12.dp))
        Text(
            text, color = Palette.RoseDeep, fontSize = 14.sp,
            modifier = Modifier.fillMaxWidth()
                .background(Palette.Blush, RoundedCornerShape(14.dp)).padding(12.dp),
        )
    }
}

@Composable
private fun field(label: String, value: String, password: Boolean = false, onChange: (String) -> Unit) {
    OutlinedTextField(
        value = value, onValueChange = onChange, label = { Text(label) }, singleLine = true,
        shape = RoundedCornerShape(16.dp),
        visualTransformation = if (password) PasswordVisualTransformation() else androidx.compose.ui.text.input.VisualTransformation.None,
        keyboardOptions = KeyboardOptions(keyboardType = if (password) KeyboardType.Password else KeyboardType.Text),
        colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = Palette.Gold, focusedLabelColor = Palette.Gold),
        modifier = Modifier.fillMaxWidth(),
    )
}

// ---------------------------------------------------------------- Login

@Composable
private fun LoginScreen(store: Store, onDone: () -> Unit) {
    var host by remember { mutableStateOf(store.host) }
    var user by remember { mutableStateOf(store.user) }
    var pass by remember { mutableStateOf("") }
    var busy by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }
    val scope = rememberCoroutineScope()
    var users by remember { mutableStateOf<List<String>>(emptyList()) }

    LaunchedEffect(host) {
        delay(300)
        val r = withContext(Dispatchers.IO) { runCatching { BlockList(host.trim(), "", "").users() } }
        users = r.getOrDefault(emptyList())
        if (users.isNotEmpty() && user !in users) user = users.first()
    }

    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Spacer(Modifier.height(24.dp))
        TvMascot(on = true, size = 150.dp)
        Spacer(Modifier.height(12.dp))
        Title("TV-Steuerung", "Melde dich mit deinem FRITZ!Box-Konto an.\nDas Passwort bleibt verschlüsselt auf diesem Handy.")
        Spacer(Modifier.height(24.dp))
        Card {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                if (users.isNotEmpty()) {
                    Text("Benutzer", fontSize = 13.sp, color = Palette.InkSoft)
                    users.forEach { u ->
                        val selected = u == user
                        Row(
                            Modifier.fillMaxWidth()
                                .background(if (selected) Palette.Blush else Color.White, RoundedCornerShape(16.dp))
                                .border(1.dp, if (selected) Palette.Gold else Palette.Rose.copy(alpha = 0.6f), RoundedCornerShape(16.dp))
                                .clickable { user = u }
                                .padding(horizontal = 16.dp, vertical = 14.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Box(Modifier.size(10.dp).background(if (selected) Palette.Gold else Palette.Rose, CircleShape))
                            Spacer(Modifier.width(12.dp))
                            Text(u, fontSize = 17.sp, color = Palette.Ink, fontWeight = if (selected) FontWeight.SemiBold else FontWeight.Normal)
                        }
                    }
                } else {
                    field("Benutzername", user) { user = it }
                }
                field("Passwort", pass, password = true) { pass = it }
                field("FRITZ!Box-Adresse", host) { host = it }
            }
        }
        ErrorText(error)
        Spacer(Modifier.height(20.dp))
        PrimaryButton(if (busy) "Verbinde …" else "Verbinden", enabled = !busy && user.isNotBlank() && pass.isNotBlank()) {
            busy = true; error = null
            scope.launch {
                val result = withContext(Dispatchers.IO) {
                    runCatching { FritzBox(host.trim(), user.trim(), pass).devices() }
                }
                busy = false
                result.onSuccess {
                    store.host = host.trim(); store.user = user.trim(); store.password = pass
                    onDone()
                }.onFailure { error = it.message ?: "Verbindung fehlgeschlagen." }
            }
        }
        Spacer(Modifier.height(16.dp))
        Text(
            "Benutzer verwaltest du in der FRITZ!Box unter System › FRITZ!Box-Benutzer.",
            fontSize = 13.sp, color = Palette.InkSoft, textAlign = TextAlign.Center,
        )
    }
}

// ---------------------------------------------------------------- Gerät wählen

@Composable
private fun PickScreen(store: Store, onBack: () -> Unit, onDone: () -> Unit) {
    var devices by remember { mutableStateOf<List<Device>?>(null) }
    var error by remember { mutableStateOf<String?>(null) }

    LaunchedEffect(Unit) {
        val r = withContext(Dispatchers.IO) { runCatching { store.box().devices() } }
        r.onSuccess { devices = it }.onFailure { error = it.message }
    }

    Column(Modifier.fillMaxSize().padding(24.dp)) {
        Spacer(Modifier.height(12.dp))
        Title("Welcher Fernseher?", "Tippe auf das Gerät, das du steuern willst.")
        Spacer(Modifier.height(20.dp))
        ErrorText(error)
        val list = devices
        if (list == null && error == null) {
            Box(Modifier.fillMaxWidth().padding(40.dp), contentAlignment = Alignment.Center) {
                CircularProgressIndicator(color = Palette.Gold)
            }
        }
        if (list != null) {
            val sorted = list.sortedByDescending {
                val n = it.name.lowercase()
                n.contains("fernseh") || n.contains("tv") || it.mac.equals(store.deviceMac, true)
            }
            LazyColumn(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                items(sorted, key = { it.mac }) { d ->
                    val selected = d.mac.equals(store.deviceMac, true)
                    Row(
                        Modifier.fillMaxWidth()
                            .background(if (selected) Palette.Blush else Color.White, RoundedCornerShape(20.dp))
                            .border(1.dp, if (selected) Palette.Gold else Palette.Rose.copy(alpha = 0.5f), RoundedCornerShape(20.dp))
                            .clickable {
                                store.deviceMac = d.mac; store.deviceName = d.name
                                onDone()
                            }
                            .padding(horizontal = 18.dp, vertical = 16.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Box(
                            Modifier.size(10.dp).background(
                                if (d.active) Palette.Sage else Palette.Rose, CircleShape,
                            )
                        )
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Text(d.name, fontSize = 17.sp, color = Palette.Ink, fontWeight = FontWeight.Medium)
                            Text(
                                (if (d.active) "online" else "offline") + (if (d.ip.isNotBlank()) " · ${d.ip}" else ""),
                                fontSize = 13.sp, color = Palette.InkSoft,
                            )
                        }
                    }
                }
            }
        } else Spacer(Modifier.weight(1f))
        TextButton(onClick = onBack, modifier = Modifier.align(Alignment.CenterHorizontally)) {
            Text("Anderes FRITZ!Box-Konto", color = Palette.InkSoft)
        }
    }
}

// ---------------------------------------------------------------- Hauptseite

@Composable
private fun MainScreen(store: Store, onSettings: () -> Unit, onLogout: () -> Unit) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    var blocked by remember { mutableStateOf<Boolean?>(null) }
    var busy by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }
    var timerAt by remember { mutableLongStateOf(store.timerAt) }
    var now by remember { mutableLongStateOf(System.currentTimeMillis()) }
    var showMenu by remember { mutableStateOf(false) }

    val notifPermission = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }

    fun refresh() {
        busy = true; error = null
        scope.launch {
            val r = withContext(Dispatchers.IO) { runCatching { store.box().isBlocked(store.deviceMac) } }
            busy = false
            r.onSuccess { blocked = it }.onFailure { error = it.message }
            timerAt = store.timerAt
        }
    }

    fun set(block: Boolean) {
        busy = true; error = null
        scope.launch {
            val r = withContext(Dispatchers.IO) {
                runCatching {
                    val box = store.box()
                    box.setBlocked(store.deviceMac, block)
                    box.isBlocked(store.deviceMac)
                }
            }
            busy = false
            r.onSuccess { blocked = it }.onFailure { error = it.message }
        }
    }

    LifecycleResumeEffect(Unit) {
        refresh()
        onPauseOrDispose { }
    }
    LaunchedEffect(timerAt) {
        while (timerAt > 0) {
            now = System.currentTimeMillis()
            if (now >= timerAt) {
                delay(4000); timerAt = store.timerAt; refresh(); break
            }
            delay(1000)
        }
    }

    val isOn = blocked == false
    val statusColor by animateColorAsState(
        when (blocked) { false -> Palette.Sage; true -> Palette.RoseDeep; else -> Palette.InkSoft }, label = "c",
    )

    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 24.dp, vertical = 12.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = { refresh() }) { Icon(Icons.Filled.Refresh, "Aktualisieren", tint = Palette.InkSoft) }
            Spacer(Modifier.weight(1f))
            IconButton(onClick = { showMenu = !showMenu }) { Icon(Icons.Filled.Settings, "Einstellungen", tint = Palette.InkSoft) }
        }
        AnimatedVisibility(showMenu) {
            Card(Modifier.padding(bottom = 12.dp)) {
                Column {
                    TextButton(onClick = onSettings) { Text("Anderes Gerät wählen", color = Palette.Ink) }
                    TextButton(onClick = onLogout) { Text("Abmelden", color = Palette.RoseDeep) }
                }
            }
        }

        TvMascot(on = isOn, size = 190.dp)
        Spacer(Modifier.height(8.dp))
        Text(store.deviceName, fontSize = 26.sp, fontFamily = FontFamily.Serif, fontWeight = FontWeight.SemiBold, color = Palette.Ink)
        Spacer(Modifier.height(10.dp))
        Row(
            Modifier.background(statusColor.copy(alpha = 0.14f), RoundedCornerShape(50)).padding(horizontal = 16.dp, vertical = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(Modifier.size(9.dp).background(statusColor, CircleShape))
            Spacer(Modifier.width(8.dp))
            Text(
                when (blocked) { false -> "Internet an"; true -> "Pausiert"; else -> "Prüfe Status …" },
                color = statusColor, fontWeight = FontWeight.Medium,
            )
        }
        ErrorText(error)
        Spacer(Modifier.height(24.dp))

        PrimaryButton(
            text = when { busy -> "Einen Moment …"; isOn -> "Internet pausieren"; else -> "Internet freigeben" },
            enabled = !busy && blocked != null,
            color = if (isOn) Palette.Ink else Palette.Gold,
        ) { set(block = isOn) }

        Spacer(Modifier.height(20.dp))
        Card {
            Column {
                Text("Timer", fontSize = 18.sp, fontWeight = FontWeight.SemiBold, color = Palette.Ink)
                Spacer(Modifier.height(4.dp))
                if (timerAt > now) {
                    val left = ((timerAt - now) / 1000).coerceAtLeast(0)
                    Text(
                        "Pausiert in %d:%02d".format(left / 60, left % 60),
                        fontSize = 30.sp, fontFamily = FontFamily.Serif, color = Palette.Gold,
                    )
                    Spacer(Modifier.height(8.dp))
                    TextButton(onClick = { TimerReceiver.cancel(ctx); timerAt = 0 }) {
                        Text("Timer abbrechen", color = Palette.RoseDeep)
                    }
                } else {
                    Text("Fernseher automatisch pausieren in …", fontSize = 14.sp, color = Palette.InkSoft)
                    Spacer(Modifier.height(12.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp), modifier = Modifier.fillMaxWidth()) {
                        listOf(10, 30, 60).forEach { m ->
                            Box(
                                Modifier.weight(1f).height(52.dp)
                                    .background(Palette.Blush, RoundedCornerShape(16.dp))
                                    .border(1.dp, Palette.Rose, RoundedCornerShape(16.dp))
                                    .clickable {
                                        if (Build.VERSION.SDK_INT >= 33) notifPermission.launch(Manifest.permission.POST_NOTIFICATIONS)
                                        TimerReceiver.schedule(ctx, m)
                                        timerAt = store.timerAt
                                        now = System.currentTimeMillis()
                                    },
                                contentAlignment = Alignment.Center,
                            ) { Text("$m Min", fontSize = 16.sp, fontWeight = FontWeight.Medium, color = Palette.Ink) }
                        }
                    }
                    Spacer(Modifier.height(8.dp))
                    Text(
                        "Das Handy muss dann im WLAN zu Hause sein.",
                        fontSize = 12.sp, color = Palette.InkSoft,
                    )
                }
            }
        }
        Spacer(Modifier.height(16.dp))
        ServicesCard(store)
        Spacer(Modifier.height(24.dp))
    }
}

// ---------------------------------------------------------------- Streaming-Dienste

@Composable
private fun ServicesCard(store: Store) {
    val scope = rememberCoroutineScope()
    var blocked by remember { mutableStateOf<Set<String>?>(null) }
    var busy by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }

    fun load() {
        busy = true; error = null
        scope.launch {
            val r = withContext(Dispatchers.IO) { runCatching { store.blockList().blockedServices() } }
            busy = false
            r.onSuccess { blocked = it }.onFailure { error = it.message }
        }
    }

    fun toggle(id: String, block: Boolean) {
        val current = blocked ?: return
        val next = if (block) current + id else current - id
        blocked = next
        busy = true; error = null
        scope.launch {
            val r = withContext(Dispatchers.IO) {
                runCatching {
                    val list = store.blockList()
                    list.setBlocked(next)
                    list.blockedServices()
                }
            }
            busy = false
            r.onSuccess { blocked = it }.onFailure { error = it.message; blocked = current }
        }
    }

    LifecycleResumeEffect(Unit) {
        load()
        onPauseOrDispose { }
    }

    Card {
        Column {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("Streaming-Dienste", fontSize = 18.sp, fontWeight = FontWeight.SemiBold, color = Palette.Ink, modifier = Modifier.weight(1f))
                if (busy) CircularProgressIndicator(color = Palette.Gold, strokeWidth = 2.dp, modifier = Modifier.size(18.dp))
            }
            Spacer(Modifier.height(4.dp))
            Text("Schalter aus = Dienst gesperrt", fontSize = 13.sp, color = Palette.InkSoft)
            Spacer(Modifier.height(8.dp))
            val current = blocked
            SERVICES.forEach { s ->
                val allowed = current != null && s.id !in current
                Row(
                    Modifier.fillMaxWidth().padding(vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Column(Modifier.weight(1f)) {
                        Text(s.name, fontSize = 17.sp, color = Palette.Ink, fontWeight = FontWeight.Medium)
                        Text(
                            when { current == null -> "…"; allowed -> "erlaubt"; else -> "gesperrt" },
                            fontSize = 13.sp, color = if (allowed) Palette.Sage else Palette.RoseDeep,
                        )
                    }
                    Switch(
                        checked = allowed,
                        enabled = current != null && !busy,
                        onCheckedChange = { on -> toggle(s.id, block = !on) },
                        colors = SwitchDefaults.colors(
                            checkedThumbColor = Color.White, checkedTrackColor = Palette.Sage,
                            uncheckedThumbColor = Color.White, uncheckedTrackColor = Palette.Rose,
                            uncheckedBorderColor = Palette.Rose,
                        ),
                    )
                }
            }
            ErrorText(error)
            Spacer(Modifier.height(6.dp))
            Text(
                "Wirkt nur, wenn der Fernseher in der FRITZ!Box ein Zugangsprofil mit aktiver Sperrliste hat. Ein laufender Film kann noch ein paar Minuten weiterlaufen.",
                fontSize = 12.sp, color = Palette.InkSoft,
            )
        }
    }
}
