from pathlib import Path

ROOT = Path("upstream/ARMSX2/platforms/android/app/src/main/java/com/armsx2")

def patch(path, old, new, label):
    file = ROOT / path
    source = file.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one match in {path}, found {count}")
    file.write_text(source.replace(old, new, 1), encoding="utf-8")
    print(f"Patched {label}: {path}")

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """    val darkenOnPress = pressed && !hasPressedSprite(cfg.id)
    Box(modifier = mod, contentAlignment = Alignment.Center) {""",
    """    val darkenOnPress = pressed && !hasPressedSprite(cfg.id)
    // Spring-based visual feedback keeps the input path immediate while making the artwork feel
    // responsive. The pointer/JNI handling above is intentionally unchanged.
    val animatedScale by androidx.compose.animation.core.animateFloatAsState(
        targetValue = when {
            !pressed -> 1f
            hasPressedSprite(cfg.id) -> 0.92f
            else -> 0.85f
        },
        animationSpec = androidx.compose.animation.core.spring(
            dampingRatio = androidx.compose.animation.core.Spring.DampingRatioNoBouncy,
            stiffness = androidx.compose.animation.core.Spring.StiffnessHigh,
        ),
        label = "clayko-touch-button-press",
    )
    Box(modifier = mod, contentAlignment = Alignment.Center) {""",
    "smooth touch-button press animation",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """                .scale(
                    when {
                        !pressed -> 1f
                        hasPressedSprite(cfg.id) -> 0.92f
                        else -> 0.85f
                    }
                ),""",
    """                .scale(animatedScale),""",
    "animated button scale",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """    val thumb = remember(cfg.id) { mutableStateOf(Offset.Zero) }
    // Floating-stick state:""",
    """    val thumb = remember(cfg.id) { mutableStateOf(Offset.Zero) }
    // Animate only the thumb's subtle contact emphasis; axis values still follow the finger
    // immediately so this never adds control latency.
    val thumbScale by androidx.compose.animation.core.animateFloatAsState(
        targetValue = if (thumb.value == Offset.Zero) 1f else 1.045f,
        animationSpec = androidx.compose.animation.core.spring(
            dampingRatio = androidx.compose.animation.core.Spring.DampingRatioNoBouncy,
            stiffness = androidx.compose.animation.core.Spring.StiffnessMedium,
        ),
        label = "clayko-analog-thumb",
    )
    // Floating-stick state:""",
    "analog-stick contact animation",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """        Image(
            painter = skinPainter("analog_stick_$stickSide") ?: skinPainter("analog_stick")
                ?: painterResource(R.drawable.pad_thumb),
            contentDescription = cfg.id.label + " thumb",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .align(Alignment.Center)
                .stickShift { baseShift.value + thumb.value }
                .size(thumbSizeDp.dp),
        )""",
    """        Image(
            painter = skinPainter("analog_stick_$stickSide") ?: skinPainter("analog_stick")
                ?: painterResource(R.drawable.pad_thumb),
            contentDescription = cfg.id.label + " thumb",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .align(Alignment.Center)
                .stickShift { baseShift.value + thumb.value }
                .scale(thumbScale)
                .size(thumbSizeDp.dp),
        )""",
    "analog thumb polish",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """        Image(
            painter = skinPainter("analog_base_$stickSide") ?: skinPainter("analog_base")
                ?: painterResource(R.drawable.pad_stick_base),
            contentDescription = cfg.id.label + " base",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .fillMaxSize()
                .stickShift { baseShift.value },
        )
        val thumbSizeDp = cfg.sizeDp * 0.62f""",
    """        Image(
            painter = skinPainter("analog_base_$stickSide") ?: skinPainter("analog_base")
                ?: painterResource(R.drawable.pad_stick_base),
            contentDescription = cfg.id.label + " base",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .fillMaxSize()
                .stickShift { baseShift.value },
        )
        // Fine cyan rim gives the analog module a cleaner, modern hardware finish without
        // replacing the original PS2 artwork or changing its hit area.
        Box(
            Modifier
                .fillMaxSize()
                .padding(2.dp)
                .border(1.dp, Color(0xFF7DD3FC).copy(alpha = 0.24f * opacity), CircleShape)
        )
        val thumbSizeDp = cfg.sizeDp * 0.62f""",
    "analog-stick visual rim",
)

patch(
    "ui/about/AboutScreen.kt",
    """                        Text(
                            str("app.credits.sfx"),
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                        )""",
    """                        Text(
                            str("app.credits.sfx"),
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                        )
                        Text(
                            "صُنع بحب بواسطة CLAYKO",
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.primary,
                            fontWeight = FontWeight.SemiBold,
                            modifier = Modifier.fillMaxWidth().padding(top = 14.dp, bottom = 16.dp),
                        )""",
    "CLAYKO creator credit",
)

print("CLAYKO UI patch applied successfully.")

# CLAYKO STATION midnight pink/blue identity.
# The default dark-blue theme keeps its deep navy surfaces, with pink as the primary
# brand accent and electric blue as the secondary highlight.
patch(
    "ui/theme/Theme.kt",
    """private val NightScheme = darkColorScheme(
    primary = ArmsBlueBright,
    onPrimary = Color(0xFF07101F),
    primaryContainer = Color(0xFF183B73),
    onPrimaryContainer = Color(0xFFD9E7FF),
    secondary = ArmsCyan,
    onSecondary = Color(0xFF001F25),
    secondaryContainer = Color(0xFF123944),
    onSecondaryContainer = Color(0xFFB9F3FF),
    tertiary = ArmsViolet,""",
    """private val NightScheme = darkColorScheme(
    primary = Color(0xFFFF4FA3),
    onPrimary = Color(0xFF210817),
    primaryContainer = Color(0xFF70234F),
    onPrimaryContainer = Color(0xFFFFD8EA),
    secondary = Color(0xFF65B8FF),
    onSecondary = Color(0xFF06182B),
    secondaryContainer = Color(0xFF173D68),
    onSecondaryContainer = Color(0xFFD6EBFF),
    tertiary = Color(0xFFFF78BD),""",
    "midnight pink and blue default theme",
)

patch(
    "ui/theme/Theme.kt",
    """private val PinkScheme = tintedDark(
    accent = Color(0xFFFFA6D2), accentContainer = Color(0xFF63284A), onAccentContainer = Color(0xFFFFD9E9),
    background = Color(0xFF1A0F16), surface = Color(0xFF22141D), surfaceRaised = Color(0xFF301C29),
    outline = Color(0xFF4E3241),
)""",
    """private val PinkScheme = tintedDark(
    accent = Color(0xFFFF4F9F), accentContainer = Color(0xFF702044), onAccentContainer = Color(0xFFFFD8E9),
    background = Color(0xFF0B1020), surface = Color(0xFF121A2B), surfaceRaised = Color(0xFF1C2940),
    outline = Color(0xFF49324F),
).copy(
    secondary = Color(0xFF65B8FF),
    onSecondary = Color(0xFF06182B),
    secondaryContainer = Color(0xFF173D68),
    onSecondaryContainer = Color(0xFFD6EBFF),
    tertiary = Color(0xFFFF8AC5),
)""",
    "deep pink theme with midnight-blue surfaces",
)

patch(
    "ui/Colors.kt",
    """    val pasx2_blue = Color(0xFF4C8DFF)""",
    """    val pasx2_blue = Color(0xFFFF4FA3)""",
    "legacy accent mapped to CLAYKO pink",
)


# CLAYKO STATION home-library animation: replace the stock blue XMB wave with a
# restrained deep-pink gradient and a soft rose ribbon. Geometry, timing and input stay intact.
patch(
    "ui/home/XmbGlView.kt",
    """        private val BG_TOP = floatArrayOf(0.02f, 0.07f, 0.20f)
        private val BG_BOT = floatArrayOf(0.18f, 0.46f, 0.96f)""",
    """        private val BG_TOP = floatArrayOf(0.12f, 0.015f, 0.065f)
        private val BG_BOT = floatArrayOf(0.88f, 0.12f, 0.43f)""",
    "premium CLAYKO pink animated home background",
)

patch(
    "ui/home/XmbGlView.kt",
    """  oColor = vec4(vec3(1.0), F * opacity * brightness);""",
    """   oColor = vec4(vec3(1.0, 0.48, 0.70), F * opacity * brightness);""",
    "soft rose XMB animated ribbon",
)

patch(
    "ui/theme/Theme.kt",
    """    const val DefaultDisplayColor: Int = 0xFF2E75F5.toInt()""",
    """    const val DefaultDisplayColor: Int = 0xFFE83E8C.toInt()""",
    "pink default library background color",
)


# CLAYKO STATION full brand pass: make the brand the visual identity across the
# library header, navigation drawer, default palette, and cold-start splash.
patch(
    "ui/common/ArmsComponents.kt",
    """@Composable
fun ArmsLogo(modifier: Modifier = Modifier, showWordmark: Boolean = true, iconSize: Dp = 42.dp) {
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        // The ARMSX2 tower mark (bagas's logo), circle-cropped so its dark square
        // corners don't show — matches the round hero render.
        Image(
            painter = painterResource(id = R.drawable.savetowerforeground),
            contentDescription = "ARMSX2",
            modifier = Modifier.size(iconSize).clip(CircleShape),
        )
        if (showWordmark) {
            Spacer(Modifier.width(12.dp))
            Text(
                text = "ARMSX2",
                color = MaterialTheme.colorScheme.onSurface,
                style = MaterialTheme.typography.titleLarge,
                fontWeight = FontWeight.Black,
                letterSpacing = 1.2.sp,
            )
        }
    }
}""",
    """@Composable
fun ArmsLogo(modifier: Modifier = Modifier, showWordmark: Boolean = true, iconSize: Dp = 42.dp) {
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        Box(
            modifier = Modifier.size(iconSize),
            contentAlignment = Alignment.Center,
        ) {
            Canvas(Modifier.fillMaxSize()) {
                val stroke = size.minDimension * 0.075f
                drawCircle(
                    brush = Brush.sweepGradient(
                        listOf(Color(0xFFFF4FA3), Color(0xFF65B8FF), Color(0xFFFF4FA3)),
                    ),
                    radius = size.minDimension * 0.46f,
                    style = Stroke(width = stroke),
                )
                drawCircle(
                    color = Color(0xFF702044).copy(alpha = 0.72f),
                    radius = size.minDimension * 0.36f,
                )
            }
            Text(
                text = "C",
                color = Color.White,
                fontSize = (iconSize.value * 0.58f).sp,
                fontWeight = FontWeight.Black,
            )
            Text(
                text = "✦",
                color = Color(0xFF65B8FF),
                fontSize = (iconSize.value * 0.24f).sp,
                modifier = Modifier.align(Alignment.TopEnd),
            )
        }
        if (showWordmark) {
            Spacer(Modifier.width(11.dp))
            Column(verticalArrangement = Arrangement.Center) {
                Text(
                    text = "CLAYKO",
                    color = MaterialTheme.colorScheme.onSurface,
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Black,
                    letterSpacing = 1.8.sp,
                )
                Text(
                    text = "STATION",
                    color = MaterialTheme.colorScheme.primary,
                    fontSize = 9.sp,
                    fontWeight = FontWeight.Bold,
                    letterSpacing = 3.2.sp,
                )
            }
        }
    }
}""",
    "replace upstream project mark with CLAYKO brand lockup",
)

patch(
    "ui/home/HomeScreen.kt",
    """                    title = str("games.section.library"),
                    subtitle = if (state.scanning) {
                        str("games.scanningRoms")
                    } else if (com.armsx2.ArcadeOnly.enabled.value) {
                        // Arcade games only says so where the game count is, so the rest of the
                        // library is never just missing.
                        "${str("games.library.arcadeGames")}: ${state.allGames.count(com.armsx2.ArcadeOnly::isArcade)}"
                    } else {
                        "${str("games.library.totalGames")}: ${state.allGames.size}"
                    },""",
    """                    title = "CLAYKO STATION",
                    subtitle = str("games.section.library") + "  •  " + if (state.scanning) {
                        str("games.scanningRoms")
                    } else if (com.armsx2.ArcadeOnly.enabled.value) {
                        "${str("games.library.arcadeGames")}: ${state.allGames.count(com.armsx2.ArcadeOnly::isArcade)}"
                    } else {
                        "${str("games.library.totalGames")}: ${state.allGames.size}"
                    },""",
    "brand the first library screen as CLAYKO STATION",
)

patch(
    "ui/theme/Theme.kt",
    """    val mode = mutableStateOf(ThemeMode.System)""",
    """    val mode = mutableStateOf(ThemeMode.Pink)""",
    "set CLAYKO midnight-pink as initial theme",
)

patch(
    "ui/theme/Theme.kt",
    """        val stored = MainActivityRuntime.prefs.getString(PreferenceKey, ThemeMode.System.name)""",
    """        val stored = MainActivityRuntime.prefs.getString(PreferenceKey, ThemeMode.Pink.name)""",
    "default first-run theme to CLAYKO pink",
)

patch(
    "../../../res/layout/activity_boot_splash.xml",
    """    <VideoView
        android:id="@+id/boot_splash_video"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:layout_gravity="center"
        android:keepScreenOn="true" />

</FrameLayout>""",
    """    <VideoView
        android:id="@+id/boot_splash_video"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:layout_gravity="center"
        android:keepScreenOn="true" />

    <LinearLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|center_horizontal"
        android:layout_marginBottom="38dp"
        android:gravity="center"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:fontFamily="sans-serif-black"
            android:letterSpacing="0.16"
            android:shadowColor="#CCFF4FA3"
            android:shadowDx="0"
            android:shadowDy="0"
            android:shadowRadius="14"
            android:text="CLAYKO"
            android:textColor="#FFFFFFFF"
            android:textSize="29sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:fontFamily="sans-serif-medium"
            android:letterSpacing="0.42"
            android:text="STATION"
            android:textColor="#FF65B8FF"
            android:textSize="12sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="7dp"
            android:fontFamily="sans-serif"
            android:letterSpacing="0.04"
            android:text="صُنع بحب بواسطة CLAYKO"
            android:textColor="#FFFFA6D2"
            android:textSize="10sp" />
    </LinearLayout>

</FrameLayout>""",
    "add CLAYKO branded cold-start intro overlay",
)

# ---------------------------------------------------------------------------
# CLAYKO STATION frontend redesign: premium library hero, framed game cards,
# and a persistent four-destination navigation rail. Emulator/core/input code
# remains untouched.
# ---------------------------------------------------------------------------
patch(
    "ui/home/HomeScreen.kt",
    """                if (state.initialized && showSearch && !toolbarBottom) {
                    item(span = { GridItemSpan(maxLineSpan) }) { librarySearch(Modifier.fillMaxWidth()) }
                }""",
    """                item(span = { GridItemSpan(maxLineSpan) }, key = "clayko-station-hero") {
                    Surface(
                        modifier = Modifier.fillMaxWidth().padding(top = 8.dp, bottom = 5.dp),
                        shape = RoundedCornerShape(26.dp),
                        color = Color(0xE6101728),
                        border = BorderStroke(1.dp, Color(0xFFFF4FA3).copy(alpha = 0.48f)),
                        tonalElevation = 3.dp,
                        shadowElevation = 10.dp,
                    ) {
                        Box(
                            Modifier
                                .background(
                                    Brush.linearGradient(
                                        listOf(
                                            Color(0xFF35132F),
                                            Color(0xFF171B36),
                                            Color(0xFF102A43),
                                        ),
                                    ),
                                )
                                .padding(horizontal = 19.dp, vertical = 17.dp),
                        ) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Column(Modifier.weight(1f)) {
                                    Row(verticalAlignment = Alignment.CenterVertically) {
                                        Text("C", color = Color(0xFFFF73B5), fontSize = 36.sp, fontWeight = FontWeight.Black)
                                        Spacer(Modifier.width(8.dp))
                                        Column {
                                            Text("CLAYKO", color = Color.White, fontSize = 19.sp, fontWeight = FontWeight.Black, letterSpacing = 1.8.sp)
                                            Text("STATION", color = Color(0xFF65B8FF), fontSize = 9.sp, fontWeight = FontWeight.Bold, letterSpacing = 3.2.sp)
                                        }
                                    }
                                    Spacer(Modifier.height(13.dp))
                                    Text(
                                        "YOUR PLAYSTATION LIBRARY",
                                        color = Color(0xFF9CCFFF),
                                        style = MaterialTheme.typography.labelSmall,
                                        fontWeight = FontWeight.Bold,
                                        letterSpacing = 1.8.sp,
                                    )
                                    Spacer(Modifier.height(4.dp))
                                    Text(
                                        "عالم ألعابك يبدأ من هنا",
                                        color = Color.White,
                                        style = MaterialTheme.typography.titleLarge,
                                        fontWeight = FontWeight.ExtraBold,
                                    )
                                    Spacer(Modifier.height(9.dp))
                                    Row(horizontalArrangement = Arrangement.spacedBy(7.dp)) {
                                        StatusChip("\${state.allGames.size} GAMES", Color(0xFFFF79B8))
                                        StatusChip("PS2 • ARM64", Color(0xFF79C7FF))
                                    }
                                }
                                Surface(
                                    onClick = onOpenMenu,
                                    shape = RoundedCornerShape(18.dp),
                                    color = Color.White.copy(alpha = 0.08f),
                                    border = BorderStroke(1.dp, Color.White.copy(alpha = 0.16f)),
                                ) {
                                    Column(
                                        Modifier.padding(horizontal = 13.dp, vertical = 12.dp),
                                        horizontalAlignment = Alignment.CenterHorizontally,
                                    ) {
                                        Text("☰", color = Color.White, fontSize = 23.sp)
                                        Text("القائمة", color = Color.White.copy(alpha = 0.82f), style = MaterialTheme.typography.labelSmall)
                                    }
                                }
                            }
                        }
                    }
                }

                if (state.initialized && showSearch && !toolbarBottom) {
                    item(span = { GridItemSpan(maxLineSpan) }) { librarySearch(Modifier.fillMaxWidth()) }
                }""",
    "add CLAYKO premium hero banner to the library",
)

patch(
    "ui/home/HomeScreen.kt",
    """            if (toolbarBottom) {
                Column(
                    Modifier
                        .align(Alignment.BottomCenter)
                        .fillMaxWidth()
                        .padding(
                            start = 8.dp + cutout.calculateStartPadding(ld),
                            end = 8.dp + cutout.calculateEndPadding(ld),
                            bottom = BottomBarLift,
                        ),""",
    """            if (toolbarBottom) {
                Column(
                    Modifier
                        .align(Alignment.BottomCenter)
                        .fillMaxWidth()
                        .padding(
                            start = 8.dp + cutout.calculateStartPadding(ld),
                            end = 8.dp + cutout.calculateEndPadding(ld),
                            bottom = BottomBarLift + 86.dp,
                        ),""",
    "raise the legacy pinned library toolbar above CLAYKO navigation",
)

patch(
    "ui/home/HomeScreen.kt",
    """                    bottom = if (toolbarBottom) {
                        navBarBottom + 72.dp + BottomBarLift + if (searchPinned) 64.dp else 0.dp
                    } else 16.dp,""",
    """                    bottom = if (toolbarBottom) {
                        navBarBottom + 158.dp + BottomBarLift + if (searchPinned) 64.dp else 0.dp
                    } else 112.dp,""",
    "reserve space for the new floating navigation bar",
)

patch(
    "ui/home/HomeScreen.kt",
    """    Column(
        modifier = Modifier
            .fillMaxWidth()
            .combinedClickable(onClick = { onSelect(); onLaunch() }, onLongClick = onDetails),
    ) {
        GameCover(
            game,
            Modifier
                .fillMaxWidth()
                .aspectRatio(coverAspectRatio())
                .coverFrame(selected, 2.dp, MaterialTheme.colorScheme.primary, memcard = showsMemcardCover(game)),
        )
        if (coverNames()) {
            Spacer(Modifier.height(4.dp))
            Text(
                game.displayTitle(EnglishTitles.enabled.value),
                style = MaterialTheme.typography.labelSmall,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(horizontal = 2.dp),
            )
        }
    }""",
    """    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .combinedClickable(onClick = { onSelect(); onLaunch() }, onLongClick = onDetails),
        shape = RoundedCornerShape(19.dp),
        color = Color(0xB9141B2D),
        border = BorderStroke(
            if (selected) 2.dp else 1.dp,
            if (selected) MaterialTheme.colorScheme.primary
            else MaterialTheme.colorScheme.outline.copy(alpha = 0.38f),
        ),
        tonalElevation = if (selected) 5.dp else 1.dp,
        shadowElevation = if (selected) 8.dp else 3.dp,
    ) {
        Column(Modifier.padding(7.dp)) {
            GameCover(
                game,
                Modifier
                    .fillMaxWidth()
                    .aspectRatio(coverAspectRatio())
                    .coverFrame(selected, 2.dp, MaterialTheme.colorScheme.primary, memcard = showsMemcardCover(game)),
            )
            Spacer(Modifier.height(7.dp))
            Text(
                game.displayTitle(EnglishTitles.enabled.value),
                style = MaterialTheme.typography.labelMedium,
                fontWeight = FontWeight.SemiBold,
                maxLines = 2,
                minLines = 2,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(horizontal = 3.dp),
            )
            Spacer(Modifier.height(5.dp))
            GameMetadata(game)
        }
    }""",
    "redesign game tiles as premium CLAYKO cards",
)

patch(
    "navigation/AppNavigation.kt",
    """import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize""",
    """import androidx.compose.foundation.background
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.ui.Alignment
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp""",
    "add Compose primitives for CLAYKO navigation",
)

patch(
    "navigation/AppNavigation.kt",
    """        NavigationDrawer(
            visible = drawerOpen,
            selected = route,
            onDismiss = { UiNavigator.drawerOpen.value = false },
            onNavigate = UiNavigator::navigate,
        )
    }
}""",
    """        NavigationDrawer(
            visible = drawerOpen,
            selected = route,
            onDismiss = { UiNavigator.drawerOpen.value = false },
            onNavigate = UiNavigator::navigate,
        )

        ClaykoBottomBar(
            route = route,
            modifier = Modifier.align(Alignment.BottomCenter),
        )
    }
}

@Composable
private fun ClaykoBottomBar(route: AppRoute, modifier: Modifier = Modifier) {
    Surface(
        modifier = modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 12.dp),
        shape = RoundedCornerShape(25.dp),
        color = Color(0xF0101728),
        border = BorderStroke(1.dp, Color(0xFF65B8FF).copy(alpha = 0.25f)),
        shadowElevation = 14.dp,
        tonalElevation = 4.dp,
    ) {
        Row(
            modifier = Modifier.fillMaxWidth().padding(horizontal = 7.dp, vertical = 7.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            ClaykoNavItem("الألعاب", "▣", route == AppRoute.Home, Modifier.weight(1f)) {
                UiNavigator.home()
            }
            ClaykoNavItem("BIOS", "◉", route is AppRoute.BiosManager, Modifier.weight(1f)) {
                UiNavigator.navigate(AppRoute.BiosManager())
            }
            ClaykoNavItem("التحكم", "⌘", route == AppRoute.ControllerManager, Modifier.weight(1f)) {
                UiNavigator.navigate(AppRoute.ControllerManager)
            }
            ClaykoNavItem("الإعدادات", "⚙", route is AppRoute.Settings, Modifier.weight(1f)) {
                UiNavigator.navigate(AppRoute.Settings())
            }
        }
    }
}

@Composable
private fun ClaykoNavItem(
    label: String,
    glyph: String,
    selected: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit,
) {
    Column(
        modifier
            .clip(RoundedCornerShape(17.dp))
            .clickable(onClick = onClick)
            .background(if (selected) Color(0xFF702044).copy(alpha = 0.72f) else Color.Transparent)
            .padding(vertical = 7.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(
            glyph,
            color = if (selected) Color(0xFFFF73B5) else Color(0xFF9BB5D5),
            fontSize = 20.sp,
            fontWeight = FontWeight.Bold,
        )
        Text(
            label,
            color = if (selected) Color.White else Color(0xFFB4C0D2),
            fontSize = 10.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
        )
    }
}""",
    "install CLAYKO four-destination floating navigation",
)

print("CLAYKO full frontend redesign patch applied successfully.")

