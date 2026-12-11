package com.clayko.station

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.FolderOpen
import androidx.compose.material.icons.filled.Gamepad
import androidx.compose.material.icons.filled.Memory
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Midnight = Color(0xFF050916)
private val DeepBlue = Color(0xFF071B3B)
private val ElectricBlue = Color(0xFF4AA8FF)
private val SoftBlue = Color(0xFF9CCFFF)
private val Muted = Color(0xFF9AAFC9)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = android.graphics.Color.rgb(5, 9, 22)
        window.navigationBarColor = android.graphics.Color.rgb(5, 9, 22)
        setContent { ClaykoStationApp() }
    }
}

@Composable
private fun ClaykoStationApp() {
    var gameName by remember { mutableStateOf<String?>(null) }
    var biosName by remember { mutableStateOf<String?>(null) }
    var notice by remember { mutableStateOf("مرحباً بك في محطتك الخاصة") }

    val gamePicker = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.OpenDocument()
    ) { uri: Uri? ->
        if (uri != null) {
            gameName = uri.lastPathSegment?.substringAfterLast('/') ?: "تم اختيار ملف اللعبة"
            notice = "تم اختيار ملف اللعبة. تشغيل المحاكاة يحتاج دمج نواة PS2."
        }
    }
    val biosPicker = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.OpenDocument()
    ) { uri: Uri? ->
        if (uri != null) {
            biosName = uri.lastPathSegment?.substringAfterLast('/') ?: "تم اختيار BIOS"
            notice = "تم اختيار ملف BIOS."
        }
    }

    MaterialTheme {
        Surface(modifier = Modifier.fillMaxSize(), color = Midnight) {
            Box(modifier = Modifier.fillMaxSize()) {
                Starfield()
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(
                            Brush.verticalGradient(
                                listOf(Color(0xD9071B3B), Color(0xE8051026), Midnight)
                            )
                        )
                        .padding(horizontal = 22.dp, vertical = 18.dp),
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Column {
                            Text("CLAYKO", color = Color.White, fontSize = 25.sp, fontWeight = FontWeight.Black, letterSpacing = 3.sp)
                            Text("STATION", color = ElectricBlue, fontSize = 13.sp, fontWeight = FontWeight.Bold, letterSpacing = 6.sp)
                        }
                        Icon(Icons.Default.Settings, contentDescription = "الإعدادات", tint = SoftBlue, modifier = Modifier.size(25.dp))
                    }

                    Spacer(Modifier.height(36.dp))

                    Box(
                        modifier = Modifier
                            .size(190.dp)
                            .clip(RoundedCornerShape(38.dp))
                            .background(
                                Brush.radialGradient(
                                    listOf(Color(0x884AA8FF), Color(0x33245CA0), Color.Transparent)
                                )
                            ),
                        contentAlignment = Alignment.Center
                    ) {
                        Canvas(Modifier.fillMaxSize()) {
                            drawCircle(Color(0x664AA8FF), radius = size.minDimension * .43f, style = Stroke(width = 2.dp.toPx()))
                            drawCircle(Color(0x334AA8FF), radius = size.minDimension * .34f, style = Stroke(width = 1.dp.toPx()))
                            drawCircle(Color(0x224AA8FF), radius = size.minDimension * .25f)
                        }
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Icon(Icons.Default.Gamepad, contentDescription = null, tint = Color.White, modifier = Modifier.size(62.dp))
                            Text("PS2", color = SoftBlue, fontSize = 29.sp, fontWeight = FontWeight.ExtraBold, letterSpacing = 4.sp)
                        }
                    }

                    Spacer(Modifier.height(18.dp))
                    Text("عُد إلى عالم PlayStation 2", color = Color.White, fontSize = 21.sp, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
                    Text("تجربة كلاسيكية بروح عصرية", color = Muted, fontSize = 13.sp, modifier = Modifier.padding(top = 7.dp))

                    Spacer(Modifier.height(28.dp))

                    StationAction(
                        title = "مكتبة الألعاب",
                        subtitle = gameName ?: "اختر لعبة بصيغة ISO أو CHD",
                        icon = { Icon(Icons.Default.FolderOpen, contentDescription = null, tint = ElectricBlue) },
                        onClick = { gamePicker.launch(arrayOf("*/*")) }
                    )
                    Spacer(Modifier.height(12.dp))
                    StationAction(
                        title = "إعداد BIOS",
                        subtitle = biosName ?: "استيراد BIOS الخاص بجهازك",
                        icon = { Icon(Icons.Default.Memory, contentDescription = null, tint = ElectricBlue) },
                        onClick = { biosPicker.launch(arrayOf("*/*")) }
                    )

                    Spacer(Modifier.height(18.dp))
                    Button(
                        onClick = { notice = "محرك المحاكاة لم يُدمج بعد؛ هذه النسخة هي تأسيس الواجهة واستيراد الملفات." },
                        modifier = Modifier.fillMaxWidth().height(54.dp),
                        shape = RoundedCornerShape(16.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF176BC0), contentColor = Color.White)
                    ) {
                        Icon(Icons.Default.Gamepad, contentDescription = null)
                        Spacer(Modifier.width(10.dp))
                        Text("بدء التشغيل", fontWeight = FontWeight.Bold, fontSize = 16.sp)
                    }

                    Spacer(Modifier.height(18.dp))
                    Text(notice, color = SoftBlue, fontSize = 12.sp, textAlign = TextAlign.Center)
                    Spacer(Modifier.weight(1f))
                    Text("CLAYKO STATION  •  BUILD 0.1.0", color = Color(0xFF617B9D), fontSize = 10.sp, letterSpacing = 1.5.sp)
                }
            }
        }
    }
}

@Composable
private fun StationAction(
    title: String,
    subtitle: String,
    icon: @Composable () -> Unit,
    onClick: () -> Unit
) {
    Card(
        modifier = Modifier.fillMaxWidth().clickable(onClick = onClick),
        shape = RoundedCornerShape(18.dp),
        colors = CardDefaults.cardColors(containerColor = Color(0xCC102746)),
        elevation = CardDefaults.cardElevation(defaultElevation = 0.dp)
    ) {
        Row(
            modifier = Modifier.fillMaxWidth().border(1.dp, Color(0x334AA8FF), RoundedCornerShape(18.dp)).padding(17.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Box(
                modifier = Modifier.size(46.dp).clip(RoundedCornerShape(14.dp)).background(Color(0x332F8DE0)),
                contentAlignment = Alignment.Center
            ) { icon() }
            Spacer(Modifier.width(14.dp))
            Column(modifier = Modifier.weight(1f)) {
                Text(title, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                Spacer(Modifier.height(4.dp))
                Text(subtitle, color = Muted, fontSize = 11.sp, maxLines = 1)
            }
            Text("›", color = ElectricBlue, fontSize = 27.sp, fontWeight = FontWeight.Light)
        }
    }
}

@Composable
private fun Starfield() {
    Canvas(Modifier.fillMaxSize()) {
        val points = listOf(
            .08f to .13f, .81f to .10f, .22f to .29f, .91f to .34f,
            .12f to .57f, .76f to .66f, .36f to .78f, .94f to .86f,
            .52f to .18f, .66f to .43f, .04f to .91f, .58f to .94f
        )
        points.forEachIndexed { index, point ->
            val radius = if (index % 3 == 0) 2.2f else 1.2f
            drawCircle(
                color = Color(0x887DBFFF),
                radius = radius.dp.toPx(),
                center = androidx.compose.ui.geometry.Offset(size.width * point.first, size.height * point.second)
            )
        }
    }
}
