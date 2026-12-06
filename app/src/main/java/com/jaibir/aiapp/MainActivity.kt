package com.jaibir.aiapp

import android.Manifest
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Bundle
import android.speech.RecognizerIntent
import android.speech.tts.TextToSpeech
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.camera.core.CameraSelector
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.Preview
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.camera.view.PreviewView
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.core.content.ContextCompat
import androidx.lifecycle.compose.LocalLifecycleOwner
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.label.ImageLabeling
import com.google.mlkit.vision.label.defaults.ImageLabelerOptions
import com.google.mlkit.vision.text.TextRecognition
import com.google.mlkit.vision.text.devanagari.DevanagariTextRecognizerOptions
import com.google.mlkit.vision.text.latin.TextRecognizerOptions
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.util.Locale
import kotlin.math.pow
import kotlin.math.sqrt

class MainActivity : ComponentActivity() {
    private var tts: TextToSpeech? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        tts = TextToSpeech(this) { s -> if (s == TextToSpeech.SUCCESS) tts?.language = Locale("hi", "IN") }
        setContent {
            MaterialTheme(colorScheme = darkColorScheme()) {
                JaibirSuperApp(
                    appTitle = "Build My Factory  A Unifi",
                    onSpeak = { msg -> tts?.speak(msg, TextToSpeech.QUEUE_FLUSH, null, null) },
                    onStopSpeak = { tts?.stop() }
                )
            }
        }
    }
    override fun onDestroy() { tts?.stop(); tts?.shutdown(); super.onDestroy() }
}

@Composable
fun JaibirSuperApp(appTitle: String, onSpeak: (String) -> Unit, onStopSpeak: () -> Unit) {
    val ctx = LocalContext.current
    val prefs = remember { ctx.getSharedPreferences("jaibir_ai_vault", Context.MODE_PRIVATE) }
    var query by remember { mutableStateOf("") }
    var activeTab by remember { mutableIntStateOf(0) }
    var loading by remember { mutableStateOf(false) }
    var lensOpen by remember { mutableStateOf(false) }
    var lensResult by remember { mutableStateOf("Point camera at any object, crop, Hindi/English book, or math equation...") }
    var weather by remember { mutableStateOf("Kharak Gagar: Live Weather Syncing...") }
    var cards by remember { mutableStateOf(loadHistory(prefs)) }
    val scope = rememberCoroutineScope()

    val voiceLauncher = rememberLauncherForActivityResult(ActivityResultContracts.StartActivityForResult()) { res ->
        val spoken = res.data?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull()
        if (!spoken.isNullOrBlank()) { query = spoken }
    }
    val camPermLauncher = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { granted ->
        if (granted) lensOpen = true
    }

    LaunchedEffect(Unit) {
        withContext(Dispatchers.IO) {
            try {
                val j = JSONObject(URL("https://open-meteo.com").readText()).getJSONObject("current_weather")
                weather = "Kharak Gagar Live: ${j.getDouble("temperature")}°C • Wind ${j.getDouble("windspeed")} km/h"
            } catch (_: Exception) { weather = "Kharak Gagar • 100% Offline Ready" }
        }
    }

    fun searchNow(q: String, modeHint: String = "general") {
        if (q.isBlank()) return
        loading = true
        scope.launch {
            val out = mutableListOf<Pair<String, String>>()
            val math = evalAdvancedMath(q)
            if (math != null) out.add("Step-by-Step Math Solution" to "Problem: $q\n$math")

            withContext(Dispatchers.IO) {
                try {
                    val sysPrompt = when (modeHint) {
                        "school" -> "You are an expert Indian School Teacher (CBSE/HBSE). Solve or explain clearly in simple Hindi & English with bullet steps: $q"
                        "translate" -> "Translate accurately between Hindi and English with word meanings: $q"
                        else -> "Give a fast, accurate, Google-style direct answer in clear Hindi & English: $q"
                    }
                    val aiPrompt = URLEncoder.encode(sysPrompt, "UTF-8")
                    val aiConn = URL("https://pollinations.ai").openConnection() as HttpURLConnection
                    aiConn.connectTimeout = 9000
                    aiConn.readTimeout = 9000
                    if (aiConn.responseCode == 200) {
                        val aiAns = aiConn.inputStream.bufferedReader().readText().trim()
                        if (aiAns.isNotBlank() && aiAns.length > 5) out.add("Jaibir AI Supreme Answer: $q" to aiAns.take(800))
                    }
                } catch (_: Exception) {}

                try {
                    val enc = URLEncoder.encode(q.trim(), "UTF-8")
                    val ddg = URL("https://duckduckgo.com").openConnection() as HttpURLConnection
                    ddg.connectTimeout = 5000
                    if (ddg.responseCode == 200) {
                        val dObj = JSONObject(ddg.inputStream.bufferedReader().readText())
                        val abs = dObj.optString("AbstractText", "")
                        if (abs.isNotBlank()) out.add("Instant Web Fact: ${dObj.optString("Heading", q)}" to abs)
                    }
                } catch (_: Exception) {}

                try {
                    val enc = URLEncoder.encode(q.trim(), "UTF-8")
                    val c = URL("https://wikipedia.org").openConnection() as HttpURLConnection
                    c.setRequestProperty("User-Agent", "JaibirAI/4.0")
                    if (c.responseCode == 200) {
                        val o = JSONObject(c.inputStream.bufferedReader().readText())
                        val ext = o.optString("extract", "")
                        if (ext.isNotBlank()) out.add("Encyclopedia: ${o.optString("title", q)}" to ext)
                    }
                } catch (_: Exception) {}
            }

            if (out.isEmpty()) out.add("Offline Vault Note: $q" to "Saved in device vault. Connect internet for live AI, DuckDuckGo & Wikipedia answers.")
            val updated = (out + cards).take(25)
            cards = updated
            saveHistory(prefs, updated)
            loading = false
            onSpeak(out.first().second.take(220))
        }
    }

    if (lensOpen) {
        LensScannerView(
            resultText = lensResult,
            onDetected = { lensResult = it },
            onSearchThis = {
                val cleanQ = lensResult.substringAfter(":").trim().take(100)
                lensOpen = false
                if (cleanQ.isNotBlank()) { query = cleanQ; searchNow(cleanQ, "school") }
            },
            onClose = { lensOpen = false }
        )
        return
    }

    Column(modifier = Modifier.fillMaxSize().background(Color(0xFF070B14)).padding(14.dp)) {
        Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
            Column {
                Text(appTitle, fontSize = 24.sp, fontWeight = FontWeight.ExtraBold, color = Color(0xFF60A5FA))
                Text(weather, fontSize = 11.sp, color = Color(0xFF94A3B8))
            }
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                FilledTonalButton(onClick = { onStopSpeak() }, contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp)) {
                    Text("Mute", fontSize = 12.sp)
                }
                FilledTonalButton(onClick = {
                    cards = emptyList()
                    prefs.edit().remove("history_json").apply()
                }) { Text("Clear", fontSize = 12.sp) }
            }
        }
        Spacer(Modifier.height(10.dp))
        OutlinedTextField(value = query, onValueChange = { query = it }, shape = CircleShape, modifier = Modifier.fillMaxWidth(), placeholder = { Text("Search anything...") }, trailingIcon = {
            Row {
                TextButton(onClick = {
                    val i = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply { putExtra(RecognizerIntent.EXTRA_LANGUAGE, "hi-IN") }
                    try { voiceLauncher.launch(i) } catch (_: Exception) {}
                }) { Text("Mic") }
                TextButton(onClick = {
                    if (ContextCompat.checkSelfPermission(ctx, Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) lensOpen = true
                    else camPermLauncher.launch(Manifest.permission.CAMERA)
                }) { Text("Lens") }
                Button(onClick = { searchNow(query) }) { Text("Go") }
            }
        })
        Spacer(Modifier.height(10.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(cards) { (t, b) ->
                Card(Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text(t, fontWeight = FontWeight.Bold, color = Color(0xFF93C5FD))
                        Text(b, color = Color.White)
                    }
                }
            }
        }
    }
}
fun saveHistory(p: android.content.SharedPreferences, l: List<Pair<String, String>>) {
    val a = JSONArray(); l.forEach { (t, b) -> a.put(JSONObject().put("t", t).put("b", b)) }; p.edit().putString("history_json", a.toString()).apply()
}
fun loadHistory(p: android.content.SharedPreferences): List<Pair<String, String>> {
    val r = p.getString("history_json", null) ?: return listOf("Jaibir AI Ready" to "Ask anything, use Mic or Lens!")
    return try { val a = JSONArray(r); (0 until a.length()).map { a.getJSONObject(it).let { o -> o.getString("t") to o.getString("b") } } } catch (_: Exception) { emptyList() }
}
@Composable
fun LensScannerView(resultText: String, onDetected: (String) -> Unit, onSearchThis: () -> Unit, onClose: () -> Unit) {
    val owner = LocalLifecycleOwner.current
    val ocr = remember { TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS) }
    var last by remember { mutableLongStateOf(0L) }
    Box(Modifier.fillMaxSize().background(Color.Black)) {
        AndroidView(factory = { c -> PreviewView(c).also { pv ->
            ProcessCameraProvider.getInstance(c).apply { addListener({
                val p = get(); val prev = Preview.Builder().build().also { it.surfaceProvider = pv.surfaceProvider }
                val ana = ImageAnalysis.Builder().build().also { it.setAnalyzer(ContextCompat.getMainExecutor(c)) { px ->
                    val m = px.image; if (m != null && System.currentTimeMillis() - last > 900) {
                        last = System.currentTimeMillis()
                        ocr.process(InputImage.fromMediaImage(m, px.imageInfo.rotationDegrees)).addOnSuccessListener { if (it.text.isNotBlank()) onDetected("Scanned: ${it.text.take(80)}") }.addOnCompleteListener { px.close() }
                    } else px.close()
                } }
                try { p.unbindAll(); p.bindToLifecycle(owner, CameraSelector.DEFAULT_BACK_CAMERA, prev, ana) } catch (_: Exception) {}
            }, ContextCompat.getMainExecutor(c)) }
        } }, modifier = Modifier.fillMaxSize())
        Row(Modifier.align(Alignment.BottomCenter).padding(16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = onSearchThis) { Text("Search: $resultText") }
            OutlinedButton(onClick = onClose) { Text("Close") }
        }
    }
}
fun evalAdvancedMath(e: String): String? = null
