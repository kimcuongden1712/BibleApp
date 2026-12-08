package vn.ngoiloibible.ui

import android.app.Activity
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.SuggestionChipDefaults
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.BottomSheetDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.runtime.Composable
import androidx.compose.runtime.SideEffect
import androidx.compose.ui.platform.LocalView
import androidx.core.view.WindowCompat
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.sp

private val PaperColors = lightColorScheme(
    primary = Color(0xFF1F4B3E), onPrimary = Color(0xFFFFFEF9),
    primaryContainer = Color(0xFFE2EBDF), onPrimaryContainer = Color(0xFF1F4B3E),
    secondary = Color(0xFF1F4B3E), onSecondary = Color(0xFFFFFEF9),
    secondaryContainer = Color(0xFFE2EBDF), onSecondaryContainer = Color(0xFF1F4B3E),
    background = Color(0xFFF7F4ED), onBackground = Color(0xFF233A32),
    surface = Color(0xFFFFFEF9), onSurface = Color(0xFF233A32),
    surfaceVariant = Color(0xFFEDEFE7), onSurfaceVariant = Color(0xFF5C6B62),
    outline = Color(0xFFDCDDD3), outlineVariant = Color(0xFFDCDDD3),
    error = Color(0xFF9E342B), errorContainer = Color(0xFFFBECE6),
    onError = Color(0xFFFFFEF9), onErrorContainer = Color(0xFF9E342B),
    tertiary = Color(0xFF1F4B3E), onTertiary = Color(0xFFFFFEF9),
    tertiaryContainer = Color(0xFFE2EBDF), onTertiaryContainer = Color(0xFF1F4B3E),
    inverseSurface = Color(0xFF1F4B3E), inverseOnSurface = Color(0xFFFFFEF9), inversePrimary = Color(0xFFE2EBDF),
    scrim = Color(0xFF092016), surfaceTint = Color(0xFFFFFEF9),
    // Material3 defaults otherwise introduce a separate, tinted surface palette.
    surfaceDim = Color(0xFFF7F4ED), surfaceBright = Color(0xFFFFFEF9),
    surfaceContainerLowest = Color(0xFFFFFEF9), surfaceContainerLow = Color(0xFFFFFEF9),
    surfaceContainer = Color(0xFFFFFEF9), surfaceContainerHigh = Color(0xFFFFFEF9),
    surfaceContainerHighest = Color(0xFFE2EBDF),
)

@Composable
internal fun readerIsLight() = MaterialTheme.colorScheme.background == PaperColors.background

@Composable
internal fun readerFieldColors() = if (readerIsLight()) OutlinedTextFieldDefaults.colors(
    focusedContainerColor = PaperColors.surface, unfocusedContainerColor = PaperColors.surface,
    disabledContainerColor = PaperColors.surface, errorContainerColor = PaperColors.surface,
    focusedBorderColor = PaperColors.primary, unfocusedBorderColor = PaperColors.outlineVariant,
    cursorColor = PaperColors.primary, unfocusedLeadingIconColor = PaperColors.onSurfaceVariant,
    unfocusedTrailingIconColor = PaperColors.onSurfaceVariant,
) else OutlinedTextFieldDefaults.colors()

@Composable
internal fun readerListColors() = if (readerIsLight()) ListItemDefaults.colors(containerColor = PaperColors.background)
    else ListItemDefaults.colors()

@Composable
internal fun readerSuggestionColors() = if (readerIsLight()) SuggestionChipDefaults.suggestionChipColors(
    containerColor = PaperColors.surface, labelColor = PaperColors.primary,
) else SuggestionChipDefaults.suggestionChipColors()

@Composable
internal fun readerNavigationColors() = if (readerIsLight()) NavigationBarItemDefaults.colors(
    selectedIconColor = PaperColors.primary, selectedTextColor = PaperColors.primary,
    indicatorColor = PaperColors.primaryContainer,
    unselectedIconColor = PaperColors.onSurfaceVariant, unselectedTextColor = PaperColors.onSurfaceVariant,
) else NavigationBarItemDefaults.colors()

@Composable
@OptIn(ExperimentalMaterial3Api::class)
internal fun readerSheetScrim() = if (readerIsLight()) Color(0x70092016) else BottomSheetDefaults.ScrimColor

private val NightColors = darkColorScheme(
    primary = Color(0xFFB6D0BC), onPrimary = Color(0xFF173126),
    primaryContainer = Color(0xFF304C3C), onPrimaryContainer = Color(0xFFB6D0BC),
    secondary = Color(0xFFB6D0BC), onSecondary = Color(0xFF173126),
    secondaryContainer = Color(0xFF304C3C), onSecondaryContainer = Color(0xFFB6D0BC),
    background = Color(0xFF14241E), onBackground = Color(0xFFE8EDE7),
    surface = Color(0xFF1C3027), onSurface = Color(0xFFE8EDE7),
    surfaceVariant = Color(0xFF243B30), onSurfaceVariant = Color(0xFFAFBCB3),
    outline = Color(0xFF92A697), outlineVariant = Color(0xFF385045),
    error = Color(0xFFFFB4AA), errorContainer = Color(0xFF472822),
)

private val ReaderTypography = Typography(
    headlineLarge = TextStyle(fontFamily = FontFamily.Serif, fontSize = 30.sp, lineHeight = 38.sp),
    headlineMedium = TextStyle(fontFamily = FontFamily.Serif, fontSize = 28.sp, lineHeight = 35.sp),
    headlineSmall = TextStyle(fontFamily = FontFamily.Serif, fontSize = 24.sp, lineHeight = 31.sp),
    bodyLarge = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 16.sp, lineHeight = 24.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 14.sp, lineHeight = 21.sp),
    labelSmall = TextStyle(fontFamily = FontFamily.SansSerif, fontSize = 12.sp, lineHeight = 18.sp),
)

@Composable
internal fun NgoiLoiTheme(theme: String, content: @Composable () -> Unit) {
    val dark = when (theme) { "dark" -> true; "light" -> false; else -> isSystemInDarkTheme() }
    val view = LocalView.current
    if (!view.isInEditMode) SideEffect {
        (view.context as? Activity)?.let { activity ->
            WindowCompat.getInsetsController(activity.window, view).apply {
                isAppearanceLightStatusBars = !dark
                isAppearanceLightNavigationBars = !dark
            }
        }
    }
    MaterialTheme(colorScheme = if (dark) NightColors else PaperColors, typography = ReaderTypography, content = content)
}
