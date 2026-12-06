package de.meik.tvsteuerung

import android.content.Context
import android.content.SharedPreferences
import androidx.security.crypto.EncryptedSharedPreferences
import androidx.security.crypto.MasterKey

/** Einstellungen; das Passwort liegt verschlüsselt auf dem Handy. */
class Store(context: Context) {
    private val prefs: SharedPreferences = try {
        EncryptedSharedPreferences.create(
            context,
            "tv_secure",
            MasterKey.Builder(context).setKeyScheme(MasterKey.KeyScheme.AES256_GCM).build(),
            EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
            EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM,
        )
    } catch (e: Exception) {
        // Fallback, falls der Android-Schlüsselspeicher streikt (privat für die App)
        context.getSharedPreferences("tv_plain", Context.MODE_PRIVATE)
    }

    var host: String
        get() = prefs.getString("host", "fritz.box") ?: "fritz.box"
        set(v) = prefs.edit().putString("host", v).apply()
    var user: String
        get() = prefs.getString("user", "") ?: ""
        set(v) = prefs.edit().putString("user", v).apply()
    var password: String
        get() = prefs.getString("password", "") ?: ""
        set(v) = prefs.edit().putString("password", v).apply()
    var deviceMac: String
        get() = prefs.getString("mac", "") ?: ""
        set(v) = prefs.edit().putString("mac", v).apply()
    var deviceName: String
        get() = prefs.getString("deviceName", "") ?: ""
        set(v) = prefs.edit().putString("deviceName", v).apply()

    /** Zeitpunkt (ms), zu dem der Timer abschaltet; 0 = kein Timer */
    var timerAt: Long
        get() = prefs.getLong("timerAt", 0L)
        set(v) = prefs.edit().putLong("timerAt", v).apply()

    val hasLogin get() = user.isNotBlank() && password.isNotBlank()
    val hasDevice get() = deviceMac.isNotBlank()

    fun box() = FritzBox(host.trim(), user.trim(), password)
    fun blockList() = BlockList(host.trim(), user.trim(), password)

    fun logout() = prefs.edit().clear().apply()
}
