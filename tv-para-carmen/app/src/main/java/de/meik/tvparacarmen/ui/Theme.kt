package de.meik.tvparacarmen.ui

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Typography
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

object CarmenColors {
    val Pink = Color(0xFFE91E63)
    val PinkDark = Color(0xFFAD1457)
    val PinkLight = Color(0xFFFF80AB)
    val Blush = Color(0xFFFFE4EF)
    val Cream = Color(0xFFFFF6FA)
    val Sun = Color(0xFFFFC23D) // kleiner spanischer Gelb-Akzent
    val Ok = Color(0xFF2EB872)
    val Amber = Color(0xFFC77700)
    val Blocked = Color(0xFFE5484D)
    val Unknown = Color(0xFFB9A3AE)

    val header = Brush.linearGradient(listOf(Color(0xFFFF5FA2), Pink, Color(0xFFC2185B)))
}

private val colors = lightColorScheme(
    primary = CarmenColors.Pink,
    onPrimary = Color.White,
    primaryContainer = Color(0xFFFFD1E3),
    onPrimaryContainer = Color(0xFF5C0029),
    secondary = CarmenColors.PinkLight,
    onSecondary = Color(0xFF4A0021),
    secondaryContainer = CarmenColors.Blush,
    onSecondaryContainer = Color(0xFF5C0029),
    tertiary = CarmenColors.Sun,
    onTertiary = Color(0xFF3D2A00),
    background = CarmenColors.Cream,
    onBackground = Color(0xFF2B1620),
    surface = Color.White,
    onSurface = Color(0xFF2B1620),
    surfaceVariant = CarmenColors.Blush,
    onSurfaceVariant = Color(0xFF7A4A5E),
    outline = Color(0xFFF3B6CF),
)

private val shapes = Shapes(
    small = RoundedCornerShape(14.dp),
    medium = RoundedCornerShape(22.dp),
    large = RoundedCornerShape(28.dp),
)

private val typography = Typography(
    headlineSmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.ExtraBold, fontSize = 24.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Bold, fontSize = 16.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp),
    labelSmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 11.sp),
)

@Composable
fun CarmenTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = colors, shapes = shapes, typography = typography, content = content)
}
