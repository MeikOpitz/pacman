package de.meik.tvparacarmen

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.activity.viewModels
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.core.content.ContextCompat
import de.meik.tvparacarmen.data.Channel
import de.meik.tvparacarmen.player.PlayerActivity
import de.meik.tvparacarmen.reminders.ReminderReceiver
import de.meik.tvparacarmen.reminders.ReminderScheduler
import de.meik.tvparacarmen.ui.AppViewModel
import de.meik.tvparacarmen.ui.CarmenApp
import de.meik.tvparacarmen.ui.CarmenTheme

class MainActivity : ComponentActivity() {

    private val vm: AppViewModel by viewModels()

    /** Sendername aus einer Erinnerung, der nach dem Laden abgespielt werden soll */
    private val pendingPlay = mutableStateOf<String?>(null)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        ReminderReceiver.ensureChannel(this)
        ReminderScheduler.rescheduleAll(this)
        handleIntent(intent)

        setContent {
            CarmenTheme {
                val notifPermission = rememberLauncherForActivityResult(
                    ActivityResultContracts.RequestPermission()
                ) { granted ->
                    if (!granted) Toast.makeText(
                        this, "Sin permiso de notificaciones no puedo avisarte 😢", Toast.LENGTH_LONG
                    ).show()
                }

                val state by vm.state.collectAsState()
                val wanted = pendingPlay.value
                LaunchedEffect(wanted, state.channels) {
                    if (wanted != null) {
                        state.channels.firstOrNull { it.name == wanted }?.let {
                            pendingPlay.value = null
                            play(it)
                        }
                    }
                }

                CarmenApp(
                    vm = vm,
                    onPlay = ::play,
                    onReminderCreated = {
                        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
                            ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) !=
                            PackageManager.PERMISSION_GRANTED
                        ) {
                            notifPermission.launch(Manifest.permission.POST_NOTIFICATIONS)
                        }
                    },
                )
            }
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handleIntent(intent)
    }

    override fun onResume() {
        super.onResume()
        vm.syncStatusesFromPlayer()
    }

    private fun handleIntent(intent: Intent?) {
        intent?.getStringExtra(ReminderReceiver.EXTRA_PLAY_CHANNEL)?.let {
            pendingPlay.value = it
            intent.removeExtra(ReminderReceiver.EXTRA_PLAY_CHANNEL)
        }
    }

    private fun play(channel: Channel) {
        val urls = channel.playableUrls
        if (urls.isNotEmpty()) {
            PlayerActivity.start(this, channel.name, urls, channel.referer)
            return
        }
        val external = channel.youtubeUrl ?: channel.web
        if (external != null) {
            runCatching { startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(external))) }
                .onFailure { Toast.makeText(this, "No se puede abrir 😕", Toast.LENGTH_SHORT).show() }
        } else {
            Toast.makeText(this, "Este canal no tiene emisión online 😕", Toast.LENGTH_SHORT).show()
        }
    }
}
