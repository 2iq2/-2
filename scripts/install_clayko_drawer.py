from pathlib import Path

ROOT = Path("upstream/ARMSX2/platforms/android/app/src/main/java/com/armsx2/navigation")
FILE = ROOT / "NavigationDrawer.kt"
source = FILE.read_text(encoding="utf-8")

def replace_once(old: str, new: str, label: str):
    global source
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one match, found {count}")
    source = source.replace(old, new, 1)
    print(f"Applied {label}")

replace_once(
    "import androidx.compose.ui.Alignment\nimport androidx.compose.ui.Modifier",
    "import androidx.compose.ui.Alignment\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.platform.LocalLayoutDirection\nimport androidx.compose.ui.unit.LayoutDirection\nimport androidx.compose.runtime.CompositionLocalProvider",
    "RTL drawer imports",
)

replace_once(
    """        AnimatedVisibility(
            visibleState = panelState,
            enter = slideInHorizontally(tween(320, easing = EaseOut)) { -it },
            exit = slideOutHorizontally(tween(220, easing = EaseIn)) { -it },
            modifier = Modifier.align(Alignment.CenterStart),
        ) {
            Surface(
                modifier = Modifier
                    .fillMaxHeight()
                    .widthIn(min = 286.dp, max = 340.dp)
                    .fillMaxWidth(0.42f),
                shape = RoundedCornerShape(topEnd = 30.dp, bottomEnd = 30.dp),
                color = MaterialTheme.colorScheme.surface,
                border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline.copy(alpha = 0.55f)),
                shadowElevation = 18.dp,
            ) {
                DrawerContent(selected, onNavigate, onDismiss)
            }
        }""",
    """        AnimatedVisibility(
            visibleState = panelState,
            enter = slideInHorizontally(tween(380, easing = EaseOut)) { it },
            exit = slideOutHorizontally(tween(280, easing = EaseIn)) { it },
            modifier = Modifier.align(Alignment.CenterEnd),
        ) {
            Surface(
                modifier = Modifier
                    .fillMaxHeight()
                    .padding(vertical = 12.dp, horizontal = 8.dp)
                    .fillMaxWidth(0.88f)
                    .widthIn(max = 390.dp),
                shape = RoundedCornerShape(30.dp),
                color = Color(0xF012192B),
                border = BorderStroke(1.dp, Color(0x55FF75B8)),
                shadowElevation = 28.dp,
            ) {
                CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {
                    DrawerContent(selected, onNavigate, onDismiss)
                }
            }
        }""",
    "right-side iOS-style floating drawer panel",
)

replace_once(
    """            .padding(horizontal = 8.dp, vertical = 16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            ArmsLogo(Modifier.weight(1f))
            StatusChip(if (MainActivityRuntime.nativeReady.value) str("backend.driver.active") else str("memcard.status.coreStarting"))
        }
        Spacer(Modifier.height(20.dp))""",
    """            .padding(horizontal = 14.dp, vertical = 18.dp),
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 2.dp, vertical = 5.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            ArmsLogo(Modifier.weight(1f))
            StatusChip(if (MainActivityRuntime.nativeReady.value) str("backend.driver.active") else str("memcard.status.coreStarting"))
        }
        Spacer(Modifier.height(18.dp))""",
    "refined drawer header spacing",
)

replace_once(
    """        title.uppercase(),
        style = MaterialTheme.typography.labelMedium,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        letterSpacing = 1.2.sp,
        modifier = Modifier.padding(horizontal = 8.dp, vertical = 6.dp),""",
    """        title,
        style = MaterialTheme.typography.labelMedium,
        color = Color(0xFFFF83BE),
        letterSpacing = 0.4.sp,
        fontWeight = FontWeight.Bold,
        modifier = Modifier.padding(horizontal = 10.dp, vertical = 8.dp),""",
    "Arabic-friendly section headings",
)

replace_once(
    """        shape = RoundedCornerShape(18.dp),
        color = if (selected) MaterialTheme.colorScheme.primaryContainer else Color.Transparent,
    ) {""",
    """        shape = RoundedCornerShape(18.dp),
        color = if (selected) Color(0xFF542345) else Color(0xFF1A263A).copy(alpha = 0.52f),
        border = if (selected) BorderStroke(1.dp, Color(0x99FF6EB5)) else BorderStroke(1.dp, Color(0x1F9BCBFF)),
    ) {""",
    "iOS-inspired soft menu tiles",
)

replace_once(
    """            modifier = Modifier.padding(horizontal = 12.dp, vertical = 14.dp),""",
    """            modifier = Modifier.padding(horizontal = 14.dp, vertical = 13.dp),""",
    "balanced menu row spacing",
)

FILE.write_text(source, encoding="utf-8")
print("CLAYKO RTL glass drawer installed.")
