package de.meik.tvsteuerung

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import android.app.Notification

/** Schaltet zum eingestellten Zeitpunkt das Internet des Fernsehers ab. */
class TimerReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent) {
        val pending = goAsync()
        val app = context.applicationContext
        Thread {
            val store = Store(app)
            val text = try {
                var lastError: Exception? = null
                var ok = false
                repeat(3) { attempt ->
                    if (ok) return@repeat
                    try {
                        store.box().setBlocked(store.deviceMac, true)
                        ok = true
                    } catch (e: Exception) {
                        lastError = e
                        Thread.sleep(3000L * (attempt + 1))
                    }
                }
                if (ok) "Fernseher ist jetzt pausiert." else throw lastError ?: Exception()
            } catch (e: Exception) {
                "Timer konnte den Fernseher nicht pausieren: ${e.message ?: "Fehler"}"
            } finally {
                store.timerAt = 0L
            }
            notify(app, text)
            pending.finish()
        }.start()
    }

    companion object {
        private const val CHANNEL = "timer"

        private fun intent(context: Context) = PendingIntent.getBroadcast(
            context, 1, Intent(context, TimerReceiver::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )

        fun schedule(context: Context, minutes: Int) {
            val at = System.currentTimeMillis() + minutes * 60_000L
            val am = context.getSystemService(AlarmManager::class.java)
            val canExact = Build.VERSION.SDK_INT < Build.VERSION_CODES.S || am.canScheduleExactAlarms()
            if (canExact) {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, intent(context))
            } else {
                am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, intent(context))
            }
            Store(context).timerAt = at
        }

        fun cancel(context: Context) {
            context.getSystemService(AlarmManager::class.java).cancel(intent(context))
            Store(context).timerAt = 0L
        }

        fun notify(context: Context, text: String) {
            val nm = context.getSystemService(NotificationManager::class.java)
            nm.createNotificationChannel(NotificationChannel(CHANNEL, "Timer", NotificationManager.IMPORTANCE_DEFAULT))
            val open = PendingIntent.getActivity(
                context, 0, Intent(context, MainActivity::class.java), PendingIntent.FLAG_IMMUTABLE,
            )
            val n = Notification.Builder(context, CHANNEL)
                .setSmallIcon(R.drawable.ic_launcher_fg)
                .setContentTitle("TV-Steuerung")
                .setContentText(text)
                .setContentIntent(open)
                .setAutoCancel(true)
                .build()
            try {
                nm.notify(2, n)
            } catch (_: SecurityException) {
            }
        }
    }
}
