from pathlib import Path

ROOT = Path("upstream/ARMSX2/platforms/android/app/src/main/java/com/armsx2")
HOME = ROOT / "ui/home/HomeScreen.kt"
source = HOME.read_text(encoding="utf-8")

anchor = """        // The keyboard is hosted once in WindowImpl, above every surface — hosting it here as
        // well would draw it twice, and a per-screen host is what made it invisible from
        // Settings (a nav destination that unmounts this screen)."""
if source.count(anchor) != 1:
    raise SystemExit("HomeScreen anchor changed; refusing unsafe patch.")

mount = """        // CLAYKO STATION original dashboard — replacing the previous PS4-like overlay.
        ClaykoNewDashboard(
            games = state.visibleGames,
            selectedIndex = state.selectedIndex,
            scanning = state.scanning,
            initialized = state.initialized,
            onSelect = { viewModel.setSelection(it) },
            onLaunch = { viewModel.launch(it) },
            onDetails = { menuGame = it },
            onOpenMenu = onOpenMenu,
            onRefresh = { viewModel.refresh() },
            modifier = Modifier.fillMaxSize(),
        )

        // The keyboard is hosted once in WindowImpl, above every surface — hosting it here as
        // well would draw it twice, and a per-screen host is what made it invisible from
        // Settings (a nav destination that unmounts this screen)."""
source = source.replace(anchor, mount, 1)
if "import androidx.compose.foundation.layout.fillMaxHeight" not in source:
    source = source.replace(
        "import androidx.compose.foundation.layout.fillMaxSize",
        "import androidx.compose.foundation.layout.fillMaxSize\nimport androidx.compose.foundation.layout.fillMaxHeight",
        1,
    )

source += r'''

// CLAYKO STATION: original asymmetrical library layout.
// clayko-station-hero: marker consumed by the static preflight.
@OptIn(ExperimentalFoundationApi::class)
@Composable
private fun ClaykoNewDashboard(
    games: List<GameInfo>,
    selectedIndex: Int,
    scanning: Boolean,
    initialized: Boolean,
    onSelect: (Int) -> Unit,
    onLaunch: (GameInfo) -> Unit,
    onDetails: (GameInfo) -> Unit,
    onOpenMenu: () -> Unit,
    onRefresh: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val index = selectedIndex.coerceIn(0, (games.size - 1).coerceAtLeast(0))
    val selected = games.getOrNull(index)
    val shelf = rememberLazyListState()
    LaunchedEffect(index) { if (games.isNotEmpty()) shelf.animateScrollToItem(index) }

    Box(modifier.background(Brush.linearGradient(listOf(Color(0xFF080D1B), Color(0xFF11172A), Color(0xFF211329))))) {
        Box(Modifier.fillMaxSize().background(
            Brush.radialGradient(listOf(Color(0x443B8FE8), Color(0x22E83E91), Color.Transparent), radius = 1200f)))
        Row(Modifier.fillMaxSize().padding(16.dp), horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            Column(
                Modifier.width(62.dp).fillMaxHeight().clip(RoundedCornerShape(21.dp))
                    .background(Color(0xCC111A2C)).border(1.dp, Color(0x229FC8F5), RoundedCornerShape(21.dp))
                    .padding(vertical = 12.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Box(Modifier.size(40.dp).clip(RoundedCornerShape(13.dp))
                    .background(Brush.linearGradient(listOf(Color(0xFFFF4F9F), Color(0xFF5C8DFF)))),
                    contentAlignment = Alignment.Center) {
                    Text("C", color = Color.White, fontSize = 22.sp, fontWeight = FontWeight.Black)
                }
                Spacer(Modifier.height(20.dp))
                RailAction("⌂", "الرئيسية", true, onRefresh)
                Spacer(Modifier.height(9.dp))
                RailAction("▤", "المكتبة", false, onOpenMenu)
                Spacer(Modifier.height(9.dp))
                RailAction("＋", "إضافة", false, onOpenMenu)
                Spacer(Modifier.weight(1f))
                RailAction("⚙", "الإعدادات", false, onOpenMenu)
                Spacer(Modifier.height(8.dp))
                Text("CLAYKO", color = Color(0xFF7184A2), fontSize = 8.sp, fontWeight = FontWeight.Bold)
            }

            Column(Modifier.weight(1f).fillMaxHeight(), verticalArrangement = Arrangement.spacedBy(11.dp)) {
                Row(Modifier.fillMaxWidth().height(52.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text("CLAYKO STATION", color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.Black, letterSpacing = 2.sp)
                        Text("مساحة ألعابك… بتجربة مختلفة", color = Color(0xFF91A4C3), fontSize = 10.sp)
                    }
                    Surface(shape = RoundedCornerShape(12.dp), color = Color(0xFF19253A),
                        border = BorderStroke(1.dp, Color(0x334E9BEF)), onClick = onRefresh) {
                        Text("↻  تحديث المكتبة", color = Color.White, fontSize = 10.sp,
                            modifier = Modifier.padding(horizontal = 13.dp, vertical = 10.dp))
                    }
                }

                Row(
                    Modifier.weight(1f).fillMaxWidth().clip(RoundedCornerShape(25.dp))
                        .background(Brush.horizontalGradient(listOf(Color(0xE51A2943), Color(0xD91B1D34), Color(0xD94B1A3B))))
                        .border(1.dp, Color(0x334F9BEA), RoundedCornerShape(25.dp)).padding(18.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(15.dp),
                ) {
                    Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                        Text("اختيارك الحالي", color = Color(0xFFFF82BB), fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.height(10.dp))
                        Text(selected?.displayTitle(EnglishTitles.enabled.value) ?: "ابدأ مكتبتك",
                            color = Color.White, fontSize = 24.sp, fontWeight = FontWeight.ExtraBold,
                            maxLines = 2, overflow = TextOverflow.Ellipsis)
                        Spacer(Modifier.height(8.dp))
                        Text(when {
                            scanning -> "يتم الآن فحص مجلدات الألعاب…"
                            !initialized -> "تهيئة مكتبة الألعاب…"
                            selected != null -> "اللعبة محددة. اضغط تشغيل للبدء."
                            else -> "أضف مجلد ألعاب PS2 حتى تظهر أغلفتها هنا."
                        }, color = Color(0xFFB8C5DA), fontSize = 12.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
                        Spacer(Modifier.height(15.dp))
                        Surface(shape = RoundedCornerShape(12.dp), color = Color(0xFFFF4F9F),
                            onClick = { selected?.let(onLaunch) ?: onOpenMenu() }) {
                            Text(if (selected == null) "＋  إضافة ألعاب" else "▶  تشغيل اللعبة",
                                color = Color.White, fontSize = 12.sp, fontWeight = FontWeight.Bold,
                                modifier = Modifier.padding(horizontal = 17.dp, vertical = 11.dp))
                        }
                        Spacer(Modifier.height(9.dp))
                        Text(games.size.toString() + " لعبة", color = Color(0xFF9CB4D4), fontSize = 11.sp)
                    }
                    Box(Modifier.width(145.dp).height(195.dp).clip(RoundedCornerShape(16.dp))
                        .background(Color(0xFF0D1526)).border(1.dp, Color(0x66FFFFFF), RoundedCornerShape(16.dp))
                        .clickable { selected?.let(onLaunch) ?: onOpenMenu() }, contentAlignment = Alignment.Center) {
                        if (selected != null) GameCover(selected, Modifier.fillMaxSize())
                        else Text("PS2", color = Color(0xFFFF79B9), fontSize = 38.sp, fontWeight = FontWeight.Black)
                    }
                }

                Column(Modifier.fillMaxWidth().height(195.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("مكتبة الألعاب", color = Color.White, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                            Text("حدد لعبة أولاً، ثم شغّلها من البطاقة الرئيسية", color = Color(0xFF879BB9), fontSize = 10.sp)
                        }
                        Text(if (games.isEmpty()) "فارغة" else (index + 1).toString() + " / " + games.size,
                            color = Color(0xFFFF82BB), fontSize = 11.sp, fontWeight = FontWeight.Bold)
                    }
                    if (games.isEmpty()) {
                        Surface(Modifier.fillMaxWidth().weight(1f).clickable(onClick = onOpenMenu),
                            shape = RoundedCornerShape(17.dp), color = Color(0x99131F33),
                            border = BorderStroke(1.dp, Color(0x334B8ED0))) {
                            Box(contentAlignment = Alignment.Center) {
                                Text(if (scanning) "جارٍ البحث عن الألعاب…" else "＋   افتح القائمة لإضافة مجلد ألعاب",
                                    color = Color(0xFFC2D2E8), fontSize = 12.sp)
                            }
                        }
                    } else {
                        LazyRow(state = shelf, modifier = Modifier.fillMaxWidth().weight(1f),
                            horizontalArrangement = Arrangement.spacedBy(10.dp),
                            contentPadding = PaddingValues(horizontal = 3.dp, vertical = 4.dp)) {
                            itemsIndexed(games, key = { _, game -> "clayko-new-" + game.uri }) { i, game ->
                                val active = i == index
                                Surface(
                                    Modifier.width(100.dp).fillMaxSize().graphicsLayer {
                                        val scale = if (active) 1.035f else 1f
                                        scaleX = scale
                                        scaleY = scale
                                    }.combinedClickable(onClick = { onSelect(i) }, onLongClick = { onDetails(game) }),
                                    shape = RoundedCornerShape(14.dp), color = Color(0xFF141F32),
                                    border = BorderStroke(if (active) 2.dp else 1.dp,
                                        if (active) Color(0xFFFF69AD) else Color(0x334E80B7)),
                                    shadowElevation = if (active) 8.dp else 2.dp,
                                ) {
                                    Column(Modifier.fillMaxSize().padding(6.dp)) {
                                        GameCover(game, Modifier.fillMaxWidth().weight(1f).clip(RoundedCornerShape(9.dp)))
                                        Spacer(Modifier.height(5.dp))
                                        Text(game.displayTitle(EnglishTitles.enabled.value),
                                            color = if (active) Color.White else Color(0xFFB5C4D8),
                                            fontSize = 9.sp, fontWeight = if (active) FontWeight.Bold else FontWeight.Medium,
                                            maxLines = 1, overflow = TextOverflow.Ellipsis)
                                    }
                                }
                            }
                        }
                    }
                }
                Surface(Modifier.fillMaxWidth(), shape = RoundedCornerShape(15.dp), color = Color(0xCC111A2B),
                    border = BorderStroke(1.dp, Color(0x223F8DD0))) {
                    Row(Modifier.fillMaxWidth().padding(horizontal = 13.dp, vertical = 8.dp),
                        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween) {
                        Text("CLAYKO  •  PLAY YOUR WAY", color = Color(0xFF7085A5), fontSize = 8.sp, letterSpacing = 1.sp)
                        Text("اضغط مطولاً لخيارات اللعبة", color = Color(0xFF8EA3C1), fontSize = 9.sp)
                    }
                }
            }
        }
    }
}

@Composable
private fun RailAction(glyph: String, label: String, selected: Boolean, onClick: () -> Unit) {
    Column(Modifier.width(53.dp).clip(RoundedCornerShape(14.dp))
        .background(if (selected) Color(0xFF49213F) else Color.Transparent)
        .clickable(onClick = onClick).padding(vertical = 9.dp),
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(4.dp)) {
        Text(glyph, color = if (selected) Color(0xFFFF72B4) else Color(0xFF8DA6C8),
            fontSize = 20.sp, fontWeight = FontWeight.Bold)
        Text(label, color = if (selected) Color.White else Color(0xFF8DA0BA), fontSize = 8.sp, maxLines = 1)
    }
}
'''
