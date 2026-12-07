import json
import os
import re
import hashlib
from pathlib import Path
from typing import Dict, Any
from engine.auto_icon_forge import forge_app_icon
from engine.cosmic_guru_2526 import awaken_cosmic_guru, upgrade_infinite_memory


ANDROID_NS = "http://android.com"


def _synthesize_dynamic_title(prompt: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9\s:]", " ", prompt).strip()
    if ":" in clean:
        head = clean.split(":", 1)[0].strip()
        words = [w for w in head.split() if w.lower() not in {"build", "create", "make", "app", "an", "a", "the"}]
        if words:
            return " ".join(words[:3]).title()
    stop = {"build", "create", "make", "develop", "for", "with", "and", "the", "a", "an", "to", "in", "on", "of"}
    keywords = [w for w in clean.split() if w.lower() not in stop]
    return " ".join(keywords[:3]).title() if keywords else "Quantum Studio"


def _synthesize_dynamic_tagline(prompt: str) -> str:
    low = prompt.lower()
    if any(k in low for k in ["game", "3d", "voxel", "survival", "shooter", "craft"]):
        return "120FPS Procedural 3D Engine • Touch & Voice Ready"
    if any(k in low for k in ["search", "lens", "ocr", "scan", "ai"]):
        return "Live AI Search • Camera OCR • Bilingual Voice"
    return "Smart Autonomous Android Engine • Offline & Cloud Ready"


def _synthesize_palette(prompt: str) -> str:
    palettes = ["#00E5FF", "#7C4DFF", "#00E676", "#FF6D00", "#2979FF", "#F50057"]
    idx = int(hashlib.sha256(prompt.encode("utf-8")).hexdigest(), 16) % len(palettes)
    return palettes[idx]


class FactoryCouncil:
    def __init__(self):
        self.root = awaken_cosmic_guru
        self.app_dir = Path("app/src/main")
        self.pkg_name = self._detect_pkg_name()
        self.pkg_path = self.app_dir / "java" / Path(*self.pkg_name.split("."))

    def _detect_pkg_name(self) -> str:
        gradle = Path("app/build.gradle.kts")
        if gradle.exists():
            txt = gradle.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'namespace\s*=\s*"([^"]+)"', txt)
            if m:
                return m.group(1)
        return "com.studio.quantum.factory"

    def create_master_plan(self, user_prompt: str) -> Dict[str, Any]:
        low = user_prompt.lower()
        ptype = "GAME_3D" if any(k in low for k in ["3d", "voxel", "open-world", "opengl"]) else (
            "GAME_2D" if any(k in low for k in ["2d game", "arcade", "puzzle"]) else "APP"
        )
        return {
            "type": ptype,
            "app_name": _synthesize_dynamic_title(user_prompt),
            "tagline": _synthesize_dynamic_tagline(user_prompt),
            "primary_hex": _synthesize_palette(user_prompt),
            "files": [{"path": "MainActivity.kt"}],
        }

    def _reset_app_skeleton(self):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.glob("*.kt"):
            f.unlink()

    def _generate_auto_icon_and_theme(self, plan: Dict[str, Any]):
        try:
            forge_app_icon(plan.get("app_name", "Quantum App"), plan.get("primary_hex", "#00E5FF"))
        except Exception as e:
            print(f"[IconForge] Fallback icon used: {e}")

    def _build_secure_manifest(self, plan: Dict[str, Any]):
        self.app_dir.mkdir(parents=True, exist_ok=True)
        label = plan.get("app_name", "Quantum App").replace('"', "")
        manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <application
        android:allowBackup="false"
        android:usesCleartextTraffic="false"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="{label}"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.Material.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""
        (self.app_dir / "AndroidManifest.xml").write_text(manifest, encoding="utf-8")

    def generate_file_lines(self, user_prompt: str, plan: Dict[str, Any], fspec: Dict[str, Any]) -> str:
        return _build_clean_kotlin_app(self.pkg_name, user_prompt, plan)


def _security_audit_code(code: str, rel: str):
    for word in ["Jaibir", "Kharak Gagar", "Supreme Answer"]:
        if word.lower() in code.lower():
            raise ValueError(f"Forbidden hardcoded string '{word}' detected in {rel}")


def run_factory(user_prompt: str):
    council = FactoryCouncil()
    plan = council.create_master_plan(user_prompt)
    council._reset_app_skeleton()
    council._generate_auto_icon_and_theme(plan)
    council._build_secure_manifest(plan)

    for fspec in plan.get("files", []):
        rel = fspec["path"].lstrip("/")
        if rel.endswith(".kt"):
            code = council.generate_file_lines(user_prompt, plan, fspec)
            _security_audit_code(code, rel)
            out_file = council.pkg_path / rel
            out_file.parent.mkdir(parents=True, exist_ok=True)
            out_file.write_text(code, encoding="utf-8")

    os.makedirs(".factory_state", exist_ok=True)
    with open(".factory_state/last_blueprint.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2)
        upgrade_infinite_memory(f"Built {plan.get('type')}: {plan.get('app_name')}")
    print(f"[Factory Trunk] Z-SECURE BUILD READY: {plan.get('app_name')}")


def _brahmastra_offline_run(user_prompt: str):
    run_factory(user_prompt)


def _build_clean_kotlin_app(pkg_name: str, user_prompt: str, plan: dict) -> str:
    app_title = plan.get("app_name", "Quantum Factory Studio").replace('"', '\\"')
    safe_prompt = user_prompt[:160].replace('"', '\\"').replace("\n", " ")
    return f"""package {pkg_name}

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.speech.RecognizerIntent
import android.speech.tts.TextToSpeech
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.core.*
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.util.Locale
import kotlin.math.cos
import kotlin.math.sin

class MainActivity : ComponentActivity() {{
    private var tts: TextToSpeech? = null

    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        tts = TextToSpeech(this) {{ status ->
            if (status == TextToSpeech.SUCCESS) {{
                tts?.language = Locale("hi", "IN")
            }}
        }}
        setContent {{
            MaterialTheme(colorScheme = darkColorScheme()) {{
                QuantumFactoryStudioApp(
                    appTitle = "{app_title}",
                    initialPrompt = "{safe_prompt}",
                    onSpeak = {{ text -> speakSmart(text) }}
                )
            }}
        }}
    }}

    private fun speakSmart(text: String) {{
        val hasDevanagari = text.any {{ it in '\\u0900'..'\\u097F' }}
        tts?.language = if (hasDevanagari) Locale("hi", "IN") else Locale.US
        val clean = text.replace(Regex("[^\\\\p{{L}}\\\\p{{N}}\\\\s.,!?-]"), " ").take(450)
        tts?.speak(clean, TextToSpeech.QUEUE_FLUSH, null, "q_tts")
    }}

    override fun onDestroy() {{
        tts?.shutdown()
        super.onDestroy()
    }}
}}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun QuantumFactoryStudioApp(appTitle: String, initialPrompt: String, onSpeak: (String) -> Unit) {{
    val context = LocalContext.current
    val prefs = remember {{ context.getSharedPreferences("factory_vault", Context.MODE_PRIVATE) }}
    val scope = rememberCoroutineScope()

    var selectedTab by remember {{ mutableIntStateOf(0) }}
    var ghToken by remember {{ mutableStateOf(prefs.getString("gh_token", "") ?: "") }}
    var buildPrompt by remember {{ mutableStateOf("") }}
    var autoPilot by remember {{ mutableStateOf(true) }}
    var statusBanner by remember {{ mutableStateOf("System Optimal: 11 Engines Active | Level 66 | IQ 1800") }}
    var reporterFeed by remember {{ mutableStateOf("Flying Drone Reporter Ready: Tap to scan live ideas & upgrade") }}

    val infiniteTransition = rememberInfiniteTransition(label = "hud")
    val engineAngle by infiniteTransition.animateFloat(
        initialValue = 0f,
        targetValue = 360f,
        animationSpec = infiniteRepeatable(tween(3600, easing = LinearEasing)),
        label = "spin"
    )
    val droneFloat by infiniteTransition.animateFloat(
        initialValue = -10f,
        targetValue = 10f,
        animationSpec = infiniteRepeatable(tween(1300, easing = FastOutSlowInEasing), RepeatMode.Reverse),
        label = "fly"
    )
    val radarRadius by infiniteTransition.animateFloat(
        initialValue = 10f,
        targetValue = 42f,
        animationSpec = infiniteRepeatable(tween(1500, easing = LinearEasing)),
        label = "radar"
    )

    fun fireWorkflow(workflowFile: String, ideaText: String, label: String) {{
        if (ghToken.isBlank()) {{
            statusBanner = "पहले Builder टैब में अपना GitHub Token सेव करें!"
            onSpeak("कृपया पहले बिल्डर टैब में अपना टोकन डालें।")
            selectedTab = 2
            return
        }}
        statusBanner = "Launching $label..."
        onSpeak("$label चालू किया जा रहा है।")
        scope.launch {{
            val ok = dispatchGithubWorkflow(ghToken.trim(), workflowFile, ideaText)
            statusBanner = if (ok) "✅ $label Started! ~90s में नया APK तैयार होगा।" else "❌ Token या नेटवर्क की जाँच करें।"
        }}
    }}

    Scaffold(
        topBar = {{
            TopAppBar(
                title = {{ Text(appTitle, maxLines = 1, overflow = TextOverflow.Ellipsis, fontWeight = FontWeight.Bold) }},
                actions = {{
                    AssistChip(
                        onClick = {{ onSpeak(statusBanner) }},
                        label = {{ Text("IQ 1800", maxLines = 1) }},
                        modifier = Modifier.padding(end = 8.dp)
                    )
                }}
            )
        }},
        bottomBar = {{
            NavigationBar {{
                NavigationBarItem(
                    selected = selectedTab == 0,
                    onClick = {{ selectedTab = 0 }},
                    icon = {{ Icon(Icons.Default.Home, contentDescription = "Command") }},
                    label = {{ Text("Command", maxLines = 1, softWrap = false) }}
                )
                NavigationBarItem(
                    selected = selectedTab == 1,
                    onClick = {{ selectedTab = 1 }},
                    icon = {{ Icon(Icons.Default.Search, contentDescription = "AI Search") }},
                    label = {{ Text("AI Search", maxLines = 1, softWrap = false) }}
                )
                NavigationBarItem(
                    selected = selectedTab == 2,
                    onClick = {{ selectedTab = 2 }},
                    icon = {{ Icon(Icons.Default.Build, contentDescription = "Builder") }},
                    label = {{ Text("Builder", maxLines = 1, softWrap = false) }}
                )
            }}
        }}
    ) {{ inner ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(Brush.verticalGradient(listOf(Color(0xFF060A12), Color(0xFF0F172A), Color(0xFF05080F))))
                .padding(inner)
                .padding(14.dp)
        ) {{
            when (selectedTab) {{
                0 -> {{
                    LazyColumn(verticalArrangement = Arrangement.spacedBy(12.dp)) {{
                        item {{
                            Card(
                                shape = RoundedCornerShape(18.dp),
                                colors = CardDefaults.cardColors(containerColor = Color(0xFF16223B))
                            ) {{
                                Column(modifier = Modifier.padding(14.dp)) {{
                                    Row(
                                        modifier = Modifier.fillMaxWidth(),
                                        horizontalArrangement = Arrangement.SpaceBetween,
                                        verticalAlignment = Alignment.CenterVertically
                                    ) {{
                                        Text("24x7 Auto-Pilot Mode", color = Color(0xFF38BDF8), fontWeight = FontWeight.Bold)
                                        Switch(checked = autoPilot, onCheckedChange = {{ autoPilot = it }})
                                    }}
                                    Text(statusBanner, color = Color.White, fontSize = 13.sp)
                                }}
                            }}
                        }}
                        item {{
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.spacedBy(10.dp)
                            ) {{
                                Card(
                                    modifier = Modifier.weight(1f).clickable {{
                                        fireWorkflow(
                                            "factory-builder.yml",
                                            "[UPGRADE] Autonomous Full-Factory Self-Optimization & 100x Intelligence Boost",
                                            "Main Engine Upgrade"
                                        )
                                    }},
                                    shape = RoundedCornerShape(18.dp),
                                    colors = CardDefaults.cardColors(containerColor = Color(0xFF13263E))
                                ) {{
                                    Column(
                                        modifier = Modifier.padding(12.dp).fillMaxWidth(),
                                        horizontalAlignment = Alignment.CenterHorizontally
                                    ) {{
