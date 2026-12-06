package de.meik.tvsteuerung

import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.size
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

// Farbwelt: Rosé, Creme, Gold, feine dunkle Linien
object Palette {
    val Cream = Color(0xFFFFF8F4)
    val Blush = Color(0xFFF6D9DD)
    val Rose = Color(0xFFEBB7BF)
    val RoseDeep = Color(0xFFC97C8A)
    val Gold = Color(0xFFB8915A)
    val Ink = Color(0xFF2E2629)
    val InkSoft = Color(0xFF7A6A6F)
    val Sage = Color(0xFF7FA58C)
}

@Composable
fun TvTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = lightColorScheme(
            primary = Palette.Ink,
            onPrimary = Palette.Cream,
            secondary = Palette.Gold,
            background = Palette.Cream,
            surface = Color.White,
            onSurface = Palette.Ink,
            surfaceVariant = Palette.Blush,
            outline = Palette.Rose,
        ),
        content = content,
    )
}

/**
 * Eigenes Maskottchen: ein kleiner Fernseher mit goldener Krone.
 * An = Play-Symbol mit sanftem Leuchten, Pause = gedimmter Bildschirm mit zwei Pausenbalken.
 */
@Composable
fun TvMascot(on: Boolean, size: Dp = 180.dp, modifier: Modifier = Modifier) {
    val pulse by rememberInfiniteTransition(label = "pulse").animateFloat(
        initialValue = 0.85f, targetValue = 1f,
        animationSpec = infiniteRepeatable(tween(1400), RepeatMode.Reverse), label = "p",
    )
    Canvas(modifier.size(size)) {
        val w = this.size.width
        val s = w / 100f
        val stroke = Stroke(width = 2.4f * s, cap = StrokeCap.Round)

        // Krone
        val crown = Path().apply {
            moveTo(38 * s, 26 * s); lineTo(40 * s, 12 * s); lineTo(45.5f * s, 19 * s)
            lineTo(50 * s, 9 * s); lineTo(54.5f * s, 19 * s); lineTo(60 * s, 12 * s)
            lineTo(62 * s, 26 * s); close()
        }
        drawPath(crown, Palette.Gold)
        drawCircle(Palette.Gold, 1.8f * s, Offset(40 * s, 11 * s))
        drawCircle(Palette.Gold, 1.8f * s, Offset(50 * s, 8 * s))
        drawCircle(Palette.Gold, 1.8f * s, Offset(60 * s, 11 * s))

        // Gehäuse
        val bodyTL = Offset(14 * s, 28 * s)
        val bodySize = Size(72 * s, 54 * s)
        drawRoundRect(Color.White, bodyTL, bodySize, CornerRadius(12 * s))
        drawRoundRect(Palette.Ink, bodyTL, bodySize, CornerRadius(12 * s), style = stroke)

        // Bildschirm
        val scrTL = Offset(20 * s, 34 * s)
        val scrSize = Size(60 * s, 42 * s)
        val screen = if (on) Brush.linearGradient(
            listOf(Palette.Blush, Palette.Rose.copy(alpha = pulse)), scrTL,
            Offset(scrTL.x + scrSize.width, scrTL.y + scrSize.height),
        ) else Brush.linearGradient(listOf(Color(0xFFE9E3E4), Color(0xFFD9D1D3)))
        drawRoundRect(screen, scrTL, scrSize, CornerRadius(7 * s))

        if (on) {
            val play = Path().apply {
                moveTo(45 * s, 46 * s); lineTo(58 * s, 55 * s); lineTo(45 * s, 64 * s); close()
            }
            drawPath(play, Palette.Ink)
        } else {
            drawRoundRect(Palette.InkSoft, Offset(42 * s, 46 * s), Size(5 * s, 18 * s), CornerRadius(2 * s))
            drawRoundRect(Palette.InkSoft, Offset(53 * s, 46 * s), Size(5 * s, 18 * s), CornerRadius(2 * s))
        }

        // Füßchen
        drawLine(Palette.Ink, Offset(28 * s, 82 * s), Offset(25 * s, 90 * s), 2.4f * s, StrokeCap.Round)
        drawLine(Palette.Ink, Offset(72 * s, 82 * s), Offset(75 * s, 90 * s), 2.4f * s, StrokeCap.Round)
    }
}
