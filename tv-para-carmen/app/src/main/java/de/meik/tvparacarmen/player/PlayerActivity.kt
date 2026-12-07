package de.meik.tvparacarmen.player

import android.app.PictureInPictureParams
import android.content.Context
import android.content.Intent
import android.content.res.Configuration
import android.os.Build
import android.os.Bundle
import android.util.Rational
import android.view.ViewGroup
import android.view.WindowManager
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.media3.common.MediaItem
import androidx.media3.common.PlaybackException
import androidx.media3.common.Player
import androidx.media3.common.util.UnstableApi
import androidx.media3.datasource.DefaultHttpDataSource
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.exoplayer.source.DefaultMediaSourceFactory
import androidx.media3.ui.PlayerView
import de.meik.tvparacarmen.data.Prefs
import de.meik.tvparacarmen.data.Repository
import de.meik.tvparacarmen.data.StreamStatus

/** Vollbild-Player für HLS-Streams, mit Bild-im-Bild und automatischem Wechsel auf Ersatz-Streams. */
@androidx.annotation.OptIn(UnstableApi::class)
class PlayerActivity : ComponentActivity() {

    companion object {
        private const val EXTRA_NAME = "name"
        private const val EXTRA_URLS = "urls"
        private const val EXTRA_REFERER = "referer"

        fun start(context: Context, name: String, urls: List<String>, referer: String?) {
            context.startActivity(Intent(context, PlayerActivity::class.java).apply {
                putExtra(EXTRA_NAME, name)
                putStringArrayListExtra(EXTRA_URLS, ArrayList(urls))
                putExtra(EXTRA_REFERER, referer)
            })
        }
    }

    private var player: ExoPlayer? = null
    private var urls: List<String> = emptyList()
    private var index = 0
    private lateinit var channelName: String

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        channelName = intent.getStringExtra(EXTRA_NAME).orEmpty()
        urls = intent.getStringArrayListExtra(EXTRA_URLS).orEmpty()
        val referer = intent.getStringExtra(EXTRA_REFERER)
        if (urls.isEmpty()) { finish(); return }

        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        WindowCompat.setDecorFitsSystemWindows(window, false)
        WindowInsetsControllerCompat(window, window.decorView).apply {
            hide(WindowInsetsCompat.Type.systemBars())
            systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        }

        val http = DefaultHttpDataSource.Factory()
            .setUserAgent(Repository.USER_AGENT)
            .setAllowCrossProtocolRedirects(true)
            .setConnectTimeoutMs(10_000)
            .setReadTimeoutMs(15_000)
        if (referer != null) http.setDefaultRequestProperties(mapOf("Referer" to referer))

        val exo = ExoPlayer.Builder(this)
            .setMediaSourceFactory(DefaultMediaSourceFactory(http))
            .build()
        player = exo

        val view = PlayerView(this).apply {
            layoutParams = ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT
            )
            setBackgroundColor(android.graphics.Color.BLACK)
            this.player = exo
            keepScreenOn = true
            setShowBuffering(PlayerView.SHOW_BUFFERING_ALWAYS)
        }
        setContentView(view)

        exo.addListener(object : Player.Listener {
            override fun onPlayerError(error: PlaybackException) {
                if (index + 1 < urls.size) {
                    index++
                    playCurrent()
                } else {
                    Prefs(this@PlayerActivity).markStatus(channelName, StreamStatus.BLOCKED)
                    Toast.makeText(
                        this@PlayerActivity,
                        "😢 $channelName no se puede ver desde aquí ahora mismo",
                        Toast.LENGTH_LONG
                    ).show()
                    finish()
                }
            }

            override fun onPlaybackStateChanged(state: Int) {
                if (state == Player.STATE_READY) {
                    Prefs(this@PlayerActivity).markStatus(channelName, StreamStatus.OK)
                }
            }
        })
        playCurrent()
        Toast.makeText(this, "📺 $channelName", Toast.LENGTH_SHORT).show()
    }

    private fun playCurrent() {
        player?.apply {
            setMediaItem(MediaItem.fromUri(urls[index]))
            prepare()
            playWhenReady = true
        }
    }

    override fun onUserLeaveHint() {
        super.onUserLeaveHint()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && player?.isPlaying == true) {
            runCatching {
                enterPictureInPictureMode(
                    PictureInPictureParams.Builder().setAspectRatio(Rational(16, 9)).build()
                )
            }
        }
    }

    override fun onPictureInPictureModeChanged(isInPip: Boolean, newConfig: Configuration) {
        super.onPictureInPictureModeChanged(isInPip, newConfig)
        (findViewById<ViewGroup>(android.R.id.content).getChildAt(0) as? PlayerView)
            ?.useController = !isInPip
    }

    override fun onStop() {
        super.onStop()
        // Bild-im-Bild geschlossen oder App verlassen → Wiedergabe beenden
        player?.release()
        player = null
        finish()
    }

    override fun onDestroy() {
        player?.release()
        player = null
        super.onDestroy()
    }
}
