package de.meik.tvparacarmen.reminders

import android.annotation.SuppressLint
import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import de.meik.tvparacarmen.MainActivity
import de.meik.tvparacarmen.R
import de.meik.tvparacarmen.data.Prefs
import de.meik.tvparacarmen.data.Reminder
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object ReminderScheduler {

    /** Wie viele Minuten vor Sendungsbeginn erinnert wird */
    const val MINUTES_BEFORE = 5

    private const val EXTRA_KEY = "key"
    private const val EXTRA_TITLE = "title"
    private const val EXTRA_CHANNEL = "channel"
    private const val EXTRA_START = "start"

    fun schedule(context: Context, r: Reminder) {
        val am = context.getSystemService(AlarmManager::class.java)
        val nowMs = System.currentTimeMillis()
        val startMs = r.start * 1000
        if (startMs < nowMs - 60_000) return
        val triggerAt = maxOf(startMs - MINUTES_BEFORE * 60_000L, nowMs + 2_000)
        val pi = pendingIntent(context, r)
        val exactAllowed = Build.VERSION.SDK_INT < Build.VERSION_CODES.S || am.canScheduleExactAlarms()
        try {
            if (exactAllowed) am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, triggerAt, pi)
            else am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, triggerAt, pi)
        } catch (_: SecurityException) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, triggerAt, pi)
        }
    }

    fun cancel(context: Context, r: Reminder) {
        context.getSystemService(AlarmManager::class.java).cancel(pendingIntent(context, r))
    }

    fun rescheduleAll(context: Context) {
        val prefs = Prefs(context)
        val now = System.currentTimeMillis() / 1000
        val active = prefs.reminders.filter { it.start > now - 3600 }
        prefs.reminders = active
        active.forEach { schedule(context, it) }
    }

    private fun pendingIntent(context: Context, r: Reminder): PendingIntent {
        val intent = Intent(context, ReminderReceiver::class.java).apply {
            putExtra(EXTRA_KEY, r.key)
            putExtra(EXTRA_TITLE, r.title)
            putExtra(EXTRA_CHANNEL, r.channelName)
            putExtra(EXTRA_START, r.start)
        }
        return PendingIntent.getBroadcast(
            context, r.key.hashCode(), intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
    }

    internal fun fromIntent(intent: Intent): Reminder? {
        val key = intent.getStringExtra(EXTRA_KEY) ?: return null
        return Reminder(
            key = key,
            channelName = intent.getStringExtra(EXTRA_CHANNEL).orEmpty(),
            title = intent.getStringExtra(EXTRA_TITLE).orEmpty(),
            start = intent.getLongExtra(EXTRA_START, 0L),
        )
    }
}

class ReminderReceiver : BroadcastReceiver() {

    companion object {
        const val CHANNEL_ID = "recordatorios"
        const val EXTRA_PLAY_CHANNEL = "play_channel"

        fun ensureChannel(context: Context) {
            val nm = context.getSystemService(NotificationManager::class.java)
            if (nm.getNotificationChannel(CHANNEL_ID) == null) {
                nm.createNotificationChannel(
                    NotificationChannel(CHANNEL_ID, "Recordatorios", NotificationManager.IMPORTANCE_HIGH)
                        .apply { description = "Aviso antes de que empiece tu programa" }
                )
            }
        }
    }

    @SuppressLint("MissingPermission")
    override fun onReceive(context: Context, intent: Intent) {
        val r = ReminderScheduler.fromIntent(intent) ?: return
        ensureChannel(context)

        val open = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP
            putExtra(EXTRA_PLAY_CHANNEL, r.channelName)
        }
        val contentPi = PendingIntent.getActivity(
            context, r.key.hashCode(), open,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val time = SimpleDateFormat("HH:mm", Locale("es", "ES")).format(Date(r.start * 1000))

        val notification = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle("💖 ¡Mi amor, tu programa empieza!")
            .setContentText("${r.title} · ${r.channelName} · $time")
            .setStyle(NotificationCompat.BigTextStyle().bigText("${r.title}\n${r.channelName} a las $time\nToca para verlo 📺"))
            .setColor(0xFFE91E63.toInt())
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_REMINDER)
            .setAutoCancel(true)
            .setContentIntent(contentPi)
            .build()

        val nmc = NotificationManagerCompat.from(context)
        if (nmc.areNotificationsEnabled()) {
            try { nmc.notify(r.key.hashCode(), notification) } catch (_: SecurityException) { }
        }
    }
}

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action == Intent.ACTION_BOOT_COMPLETED ||
            intent.action == "android.intent.action.MY_PACKAGE_REPLACED"
        ) {
            ReminderScheduler.rescheduleAll(context)
        }
    }
}
