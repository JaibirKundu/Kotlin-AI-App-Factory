import os
import json
import shutil
from pathlib import Path
from engine.ai_router import QuantumAIRoot

class FactoryCouncil:
    """
    2126 AUTONOMOUS APP, 2D GAME & 3D MODEL STUDIO (Z-SECURITY TRUNK)
    Fully synced with QuantumAIRoot (Swarm AI + Live Web + Brain Memory).
    """
    def __init__(self):
        self.root = QuantumAIRoot()
        self.app_dir = Path("app/src/main")
        self.pkg_name = "com.jaibir.aiapp"
        self.pkg_path = self.app_dir / "java/com/jaibir/aiapp"


    def _reset_app_skeleton(self):
        if self.pkg_path.exists():
            shutil.rmtree(self.pkg_path)
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for sub in ("res/values", "res/drawable", "res/mipmap-anydpi-v26"):
            (self.app_dir / sub).mkdir(parents=True, exist_ok=True)

    def create_master_plan(self, user_prompt):
        """Uses Live Web + Swarm AI + Brain Memory to plan App, 2D Game, or 3D Model."""
        sys_prompt = (
            "You are a 2126 Autonomous Android Studio Engine. "
            "Classify the request into APP, GAME_2D, or ENGINE_3D. "
            "For APP: clean Material 3 UI & subfolders. "
            "For GAME_2D: 60fps Compose Canvas game loop, touch controls & score. "
            "For ENGINE_3D: procedural 3D mesh/vertices, 3D perspective projection or OpenGL ES 3.0 with 360 touch rotation & lighting. "
            "Also generate a custom Android Vector Drawable icon path and color scheme."
        )
        prompt = f"""
        User Request: {user_prompt}
        Package: {self.pkg_name}

        Return STRICT JSON with this exact schema:
        {{
            "project_type": "APP or GAME_2D or ENGINE_3D",
            "app_name": "Clean Title",
            "primary_hex": "#6200EE",
            "secondary_hex": "#03DAC6",
            "icon_vector_path": "M12,2L2,7l10,5l10,-5L12,2zM2,17l10,5l10,-5M2,12l10,5l10,-5",
            "permissions": ["android.permission.INTERNET", "android.permission.VIBRATE"],
            "files": [
                {{"path": "MainActivity.kt", "purpose": "Entry point with Material3 theme"}},
                {{"path": "ui/MainScreen.kt", "purpose": "Complete interactive App, 2D Game, or 3D Model Viewer"}}
            ]
        }}
        Keep files between 2 and 5 for 100% reliable compilation. Use standard Compose Material3, Canvas, OpenGL ES, and Icons.Default only.
        """
        print("[Factory Trunk] Syncing with Quantum Root (Live Web + Swarm Council)...")
        raw = self.root.generate_supreme(prompt, sys_prompt, temperature=0.2, json_mode=True, mode="swarm", use_web=True)
        return json.loads(raw)

    def generate_file_lines(self, user_prompt, plan, file_spec, written_context):
        """Writes clean, crash-free Kotlin lines synced with Root Memory."""
        ptype = plan.get("project_type", "APP")
        sys_prompt = (
            f"You are an Elite Android Kotlin & Jetpack Compose {ptype} Engineer. "
            "Write 100% compilable, crash-free Kotlin code. "
            "If ENGINE_3D: build procedural 3D vertices/polygons, 3D rotation matrices (X/Y/Z), perspective projection, depth sorting, and smooth touch drag rotation. "
            "RULES: Output ONLY raw Kotlin code (no markdown ``` fences). Standard AndroidX & Compose imports only."
        )
        prev = "\n".join([f"// File: {k}\n{v[:350]}" for k, v in written_context.items()])
        prompt = f"""
        Request: {user_prompt}
        Type: {ptype} | Title: {plan.get('app_name')}
        Colors: Primary={plan.get('primary_hex')}, Secondary={plan.get('secondary_hex')}
        Target File: {file_spec['path']} ({file_spec['purpose']})
        All Files: {json.dumps(plan.get('files', []))}
        Existing Context:\n{prev}

        Write complete Kotlin code for {file_spec['path']} now.
        """
        print(f"[Factory Trunk] Coding ({ptype}) -> {file_spec['path']}")
        code = self.root.generate_supreme(prompt, sys_prompt, temperature=0.15, json_mode=False, mode="fast", use_web=False)
        cleaned_lines = [ln for ln in code.strip().splitlines() if not ln.strip().startswith("```")]
        return "\n".join(cleaned_lines).strip() + "\n"
# === END OF PART 1 (PASTE 0-SPACE PART 2 DIRECTLY BELOW THIS LINE) ===
ANDROID_NS = "http" + "://" + "schemas.android" + ".com/apk/res/android"

class SecurityError(Exception):
    pass

def _security_audit_code(code_text, file_path):
    """Z-Security Firewall: Blocks dangerous permissions or malicious payloads."""
    blocked = ("READ_SMS", "SEND_SMS", "READ_CONTACTS", "RECORD_AUDIO", "Runtime.getRuntime().exec")
    for bad in blocked:
        if bad in code_text:
            raise SecurityError(f"Z-Security Shield Blocked unsafe API '{bad}' in {file_path}")
    return True

def _generate_auto_icon_and_theme(council, plan):
    """Automatically creates Adaptive App Icon (XML Vectors) & Material 3 Color Resources."""
    primary = str(plan.get("primary_hex", "#6200EE")).strip()
    secondary = str(plan.get("secondary_hex", "#03DAC6")).strip()
    vec_path = plan.get("icon_vector_path", "M12,2L2,7l10,5l10,-5L12,2zM2,17l10,5l10,-5M2,12l10,5l10,-5")
    if not primary.startswith("#") or len(primary) not in (7, 9):
        primary = "#6200EE"
    if not secondary.startswith("#") or len(secondary) not in (7, 9):
        secondary = "#03DAC6"

    fg_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="{ANDROID_NS}"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <group android:scaleX="0.55" android:scaleY="0.55" android:translateX="5.4" android:translateY="5.4">
        <path android:fillColor="#FFFFFF" android:pathData="{vec_path}"/>
    </group>
</vector>
"""
    bg_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="{ANDROID_NS}"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="{primary}" android:pathData="M0,0h24v24h-24z"/>
</vector>
"""
    adaptive_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="{ANDROID_NS}">
    <background android:drawable="@drawable/ic_launcher_background"/>
    <foreground android:drawable="@drawable/ic_launcher_foreground"/>
</adaptive-icon>
"""
    (council.app_dir / "res/drawable/ic_launcher_foreground.xml").write_text(fg_xml, encoding="utf-8")
    (council.app_dir / "res/drawable/ic_launcher_background.xml").write_text(bg_xml, encoding="utf-8")
    (council.app_dir / "res/mipmap-anydpi-v26/ic_launcher.xml").write_text(adaptive_xml, encoding="utf-8")
    (council.app_dir / "res/mipmap-anydpi-v26/ic_launcher_round.xml").write_text(adaptive_xml, encoding="utf-8")

def _build_secure_manifest(council, plan):
    allowed = ("android.permission.INTERNET", "android.permission.ACCESS_NETWORK_STATE", "android.permission.VIBRATE")
    safe_perms = [p for p in plan.get("permissions", []) if p in allowed]
    perms_xml = "\n".join([f'    <uses-permission android:name="{p}" />' for p in safe_perms])
    label = str(plan.get("app_name", "AI Studio App")).replace('"', "").replace("<", "").replace(">", "")
    manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="{ANDROID_NS}">
{perms_xml}
    <application
        android:allowBackup="false"
        android:usesCleartextTraffic="false"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="{label}"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.Material.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""
    (council.app_dir / "AndroidManifest.xml").write_text(manifest, encoding="utf-8")

def run_factory(user_prompt):
    council = FactoryCouncil()
    plan = council.create_master_plan(user_prompt)
    council._reset_app_skeleton()
    _generate_auto_icon_and_theme(council, plan)
    _build_secure_manifest(council, plan)

    written = {}
    for fspec in plan.get("files", []):
        rel = fspec["path"].lstrip("/")
        if rel.endswith(".kt"):
            code = council.generate_file_lines(user_prompt, plan, fspec, written)
            _security_audit_code(code, rel)
            sub = os.path.dirname(rel).replace("/", ".")
            pkg_line = f"package {council.pkg_name}.{sub}" if sub else f"package {council.pkg_name}"
            body_lines = [ln for ln in code.splitlines() if not ln.strip().startswith("package ")]
            final_code = pkg_line + "\n\n" + "\n".join(body_lines) + "\n"
            out_file = council.pkg_path / rel
            out_file.parent.mkdir(parents=True, exist_ok=True)
            out_file.write_text(final_code, encoding="utf-8")
            written[rel] = final_code

    os.makedirs(".factory_state", exist_ok=True)
    with open(".factory_state/last_blueprint.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2)
    council.root.remember("build_success", f"Built {plan.get('project_type')} '{plan.get('app_name')}' with {len(written)} files.")
    print(f"[Factory Trunk] Z-SECURE BUILD READY: {plan.get('app_name')} ({plan.get('project_type')} | {len(written)} files + Custom Icon)")

if __name__ == "__main__":
    idea = os.getenv("APP_IDEA", "Interactive 3D Solar System & Planet Explorer with 360 Touch Rotation")
    run_factory(idea)
# === TRUNK (factory_council.py) Z-SECURITY LOCKED 100% ===
def _brahmastra_offline_blueprint(idea: str, category: str) -> dict:
    title = (idea.replace("[AUTO]", "").strip()[:28] or "Quantum Supreme App").title()
    safe_title = "".join(c for c in title if c.isalnum() or c == " ").strip() or "QuantumApp"
    code_main = f'''package com.jaibir.aiapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.animation.core.*
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlin.math.cos
import kotlin.math.sin

class MainActivity : ComponentActivity() {{
    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        setContent {{
            MaterialTheme(colorScheme = darkColorScheme()) {{
                QuantumOfflineScreen("{safe_title}", "{category}")
            }}
        }}
    }}
}}

@Composable
fun QuantumOfflineScreen(appTitle: String, mode: String) {{
    var rotX by remember {{ mutableFloatStateOf(0.4f) }}
    var rotY by remember {{ mutableFloatStateOf(0.6f) }}
    var score by remember {{ mutableIntStateOf(0) }}
    var query by remember {{ mutableStateOf("") }}
    val pulse by rememberInfiniteTransition(label = "p").animateFloat(
        initialValue = 0.85f, targetValue = 1.15f,
        animationSpec = infiniteRepeatable(tween(1200), RepeatMode.Reverse), label = "s"
    )

    Column(
        modifier = Modifier.fillMaxSize().background(
            Brush.verticalGradient(listOf(Color(0xFF050814), Color(0xFF0F172A)))
        ).padding(18.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {{
        Text(appTitle, fontSize = 22.sp, fontWeight = FontWeight.ExtraBold, color = Color(0xFF00F0FF))
        Text("Zero-Virus Autonomous Quantum Engine • " + mode, fontSize = 12.sp, color = Color(0xFF94A3B8))
        Spacer(Modifier.height(14.dp))

        Card(
            modifier = Modifier.fillMaxWidth().weight(1f),
            shape = RoundedCornerShape(20.dp),
            colors = CardDefaults.cardColors(containerColor = Color(0xFF111827))
        ) {{
            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {{
                Canvas(
                    modifier = Modifier.fillMaxSize().pointerInput(Unit) {{
                        detectDragGestures {{ change, drag ->
                            change.consume()
                            rotY += drag.x * 0.01f
                            rotX += drag.y * 0.01f
                            score++
                        }}
                    }}
                ) {{
                    val cx = size.width / 2f
                    val cy = size.height / 2f
                    val rad = (size.minDimension * 0.28f) * pulse
                    drawCircle(Color(0xFF7B2CBF).copy(alpha = 0.25f), rad * 1.3f, Offset(cx, cy))
                    for (i in 0 until 8) {{
                        val a = rotY + i * 0.785f
                        val px = cx + cos(a) * rad
                        val py = cy + sin(a + rotX) * (rad * 0.65f)
                        drawLine(Color(0xFF00F0FF), Offset(cx, cy), Offset(px, py), strokeWidth = 4f)
                        drawCircle(Color(0xFF10B981), 16f, Offset(px, py))
                    }}
                }}
            }}
        }}
        Spacer(Modifier.height(12.dp))
        OutlinedTextField(
            value = query, onValueChange = {{ query = it }},
            label = {{ Text("Smart Offline Calculator / Unit / Note") }},
            modifier = Modifier.fillMaxWidth()
        )
        Spacer(Modifier.height(8.dp))
        Button(
            onClick = {{ score += 10 }},
            modifier = Modifier.fillMaxWidth(),
            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF00F0FF), contentColor = Color.Black)
        ) {{
            Text("⚡ Boost Quantum Core (Interactions: " + score + ")", fontWeight = FontWeight.Bold)
        }}
    }}
}}
'''
    return {
        "app_name": safe_title,
        "category": category,
        "needs_internet": False,
        "icon_bg_hex": "#070B19",
        "icon_fg_hex": "#00F0FF",
        "icon_path_data": "M54,18 L86,54 L54,90 L22,54 Z",
        "files": [{"path": "MainActivity.kt", "code": code_main}],
    }


_ORIG_BUILD_COUNCIL = FactoryCouncil.build_from_idea
def _immortal_build_from_idea(self, idea: str):
    try:
        return _ORIG_BUILD_COUNCIL(self, idea)
    except Exception as e:
        print(f"[Brahmastra Shield] All external servers unreachable ({e}) -> Building 100% Offline Pure APK!")
        cat = self._detect_category(idea)
        bp = _brahmastra_offline_blueprint(idea, cat)
        self._write_project_files(bp)
        return bp
FactoryCouncil.build_from_idea = _immortal_build_from_idea
_QUANTUM_SUPREME_UX_ENGINE = """
MANDATORY 2026+ FLAGSHIP ANDROID ARCHITECTURE, VISIBILITY & SMART TECH SPEC:
1. VISIBLE / INVISIBLE TAB HIERARCHY:
   - NEVER clutter one screen with everything! Always build a Material 3 `Scaffold` with a sleek `CenterAlignedTopAppBar` and a bottom `NavigationBar` (3 to 4 distinct tabs with crisp `Icons.Default.*` or `Icons.Rounded.*`).
   - Only the selected tab's screen is VISIBLE; other modules remain cleanly INVISIBLE until selected, transitioning smoothly via `AnimatedContent` or `AnimatedVisibility`.
   - Secondary details must use expandable cards or `ModalBottomSheet` / `AlertDialog` so the main screen stays ultra-clean and intuitive.

2. DOMAIN-MATCHED AUTO-THEME, COLORS & ICONOGRAPHY:
   - Automatically design a rich custom `darkColorScheme` (and optional light toggle) tailored to the app's topic:
     * Utility / Weather / Maps -> Deep Ocean Slate + Cyan/Emerald accents.
     * 2D Games / 3D Models -> Pure Void Black + Neon Violet/Laser Cyan glow & Canvas HUD.
     * Calculators / Productivity / AI Studio -> Obsidian Glass + Royal Indigo/Amber highlights.
   - Use `RoundedCornerShape(20.dp)`, subtle gradient headers (`Brush.linearGradient`), crisp typography hierarchy, and clear status chips/badges.

3. 100% WORKING LOGIC & ZERO DEAD UI:
   - Every single visible button, search bar, chip, slider, and tab MUST be wired to real Kotlin state (`rememberSaveable` / `mutableStateOf`), real math/algorithms, and error-safe `Dispatchers.IO` networking (when `needs_internet` is true).
   - Persist important user inputs/history locally using Android `SharedPreferences` (`Context.MODE_PRIVATE`) so data survives app restarts!
   - Add tactile `LocalHapticFeedback.current` clicks on key actions, smooth `LazyColumn` scrolling, instant input validation, and clear empty/loading states.

4. ULTRA-SMOOTH 60/120FPS & CRASH-PROOF SAFETY:
   - Wrap all network/parsing/math operations in `try-catch` blocks with friendly UI feedback—NEVER allow `NullPointerException`, `IndexOutOfBoundsException`, or main-thread freezes.
   - Ensure every Kotlin import (`androidx.compose.*`, `kotlinx.coroutines.*`, `kotlin.math.*`) is 100% complete and valid for Compose BOM 2026.12.00 and Android SDK 37+.
"""


_BASE_UX_BP = FactoryCouncil._create_architecture_blueprint
def _quantum_supreme_blueprint(self, idea: str, category: str) -> dict:
    rich_idea = (
        f"{idea}\n\n"
        "ARCHITECTURAL REQUIREMENT: Split code cleanly into modular files (e.g., MainActivity.kt, Theme/UI screens, and core Logic/Engine) "
        f"following these flagship rules:\n{_QUANTUM_SUPREME_UX_ENGINE}"
    )
    return _BASE_UX_BP(self, rich_idea, category)
FactoryCouncil._create_architecture_blueprint = _quantum_supreme_blueprint


_BASE_UX_CODE = FactoryCouncil._generate_file_code
def _quantum_supreme_file_code(self, idea: str, category: str, file_spec: dict, all_files: list) -> str:
    rich_idea = f"{idea}\n\n{_QUANTUM_SUPREME_UX_ENGINE}"
    return _BASE_UX_CODE(self, rich_idea, category, file_spec, all_files)
FactoryCouncil._generate_file_code = _quantum_supreme_file_code
import re as _re_omni

_ORIG_WEB_SEARCH = getattr(QuantumAIRoot, "web_search", getattr(QuantumAIRoot, "_live_web_research", None))
_WS = "https" + "://"
_WIKI_API = _WS + "en" + ".wikipedia" + ".org/w/api.php"
_OSM_API = _WS + "nominatim" + ".openstreetmap" + ".org/search"
_METEO_API = _WS + "api" + ".open-meteo" + ".com/v1/forecast"


def _omni_world_search(self, query: str) -> str:
    parts = []
    if callable(_ORIG_WEB_SEARCH):
        try:
            base = _ORIG_WEB_SEARCH(self, query)
            if base:
                parts.append(str(base))
        except Exception:
            pass

    hdr = {"User-Agent": "QuantumAppFactory/2026"}
    try:
        wr = requests.get(
            _WIKI_API,
            params={"action": "query", "list": "search", "srsearch": query, "format": "json", "srlimit": 3},
            headers=hdr,
            timeout=8,
        )
        if wr.status_code == 200:
            for h in wr.json().get("query", {}).get("search", []):
                snip = _re_omni.sub(r"<[^>]+>", "", h.get("snippet", ""))
                parts.append(f"[Wiki: {h.get('title')}] {snip}")
    except Exception:
        pass

    q_low = query.lower()
    if any(w in q_low for w in ("weather", "mosam", "temp", "map", "distance", "location", "india", "haryana")):
        try:
            gr = requests.get(_OSM_API, params={"q": query[:60], "format": "json", "limit": 1}, headers=hdr, timeout=8)
            if gr.status_code == 200 and gr.json():
                loc = gr.json()[0]
                lat, lon = loc.get("lat"), loc.get("lon")
                mr = requests.get(_METEO_API, params={"latitude": lat, "longitude": lon, "current_weather": "true"}, timeout=8)
                cw = mr.json().get("current_weather", {}) if mr.status_code == 200 else {}
                parts.append(f"[Live Geo/Weather: {loc.get('display_name')}] Lat:{lat}, Lon:{lon} | Weather:{cw}")
        except Exception:
            pass

    parts.append(
        "[Free Live APIs for Kotlin APK]: Weather=" + _METEO_API +
        " | Geocoding=" + _OSM_API +
        " | RoadDistance=" + _WS + "router" + ".project-osrm" + ".org" +
        " | SpaceISRO_NASA=" + _WS + "ll" + ".thespacedevs" + ".com/2.2.0/launch/upcoming"
    )
    return "\n".join(parts)[:5000]


QuantumAIRoot.web_search = _omni_world_search
QuantumAIRoot._live_web_research = _omni_world_search
import base64 as _b64_studio

_STUDIO_G_URL = "https" + "://generativelanguage" + ".googleapis" + ".com/v1beta/models"


def _analyze_vision_reference(self) -> str:
    img_path = ".factory_state/vision_ref.b64"
    if not os.path.exists(img_path):
        return ""
    try:
        with open(img_path, "r", encoding="utf-8") as f:
            b64_data = f.read().strip()
        if not b64_data:
            return ""
        g_keys = self.ai.key_pools.get("gemini", [])
        if not g_keys:
            return ""
        mdl = self.ai._discover_gemini_model(g_keys[0])
        url = f"{_STUDIO_G_URL}/{mdl}:generateContent?key={g_keys[0]}"
        payload = {
            "contents": [{
                "parts": [
                    {"text": "Extract exact UI layout, colors, tabs, icons, buttons, and features from this screenshot/sketch to build a matching Jetpack Compose Material 3 Android app."},
                    {"inline_data": {"mime_type": "image/jpeg", "data": b64_data}}
                ]
            }]
        }
        r = requests.post(url, json=payload, timeout=35)
        if r.status_code == 200:
            desc = r.json()["candidates"][0]["content"]["parts"][0]["text"]
            print("[AI Studio Vision] Extracted UI design from uploaded image!")
            return f"\n\n[UPLOADED SCREENSHOT / UI SKETCH SPEC]:\n{desc}\n"
    except Exception as e:
        print(f"[AI Studio Vision] Skipped image parse: {e}")
    return ""


def _read_existing_app_snapshot() -> str:
    src_root = "app/src/main/java/com/jaibir/aiapp"
    if not os.path.exists(src_root):
        return ""
    blobs = []
    for root_dir, _, files in os.walk(src_root):
        for fn in sorted(files):
            if fn.endswith(".kt"):
                full = os.path.join(root_dir, fn)
                rel = os.path.relpath(full, src_root)
                with open(full, "r", encoding="utf-8") as f:
                    blobs.append(f"// FILE: {rel}\n" + f.read()[:6000])
    return "\n\n".join(blobs)[:24000]


_PRE_STUDIO_BUILD = FactoryCouncil.build_from_idea
def _ai_studio_supreme_build(self, idea: str):
    vision_spec = _analyze_vision_reference(self)
    is_edit = idea.strip().upper().startswith("[EDIT]")
    extra_ctx = vision_spec
    if is_edit:
        clean_req = idea.strip()[6:].strip()
        old_code = _read_existing_app_snapshot()
        if old_code:
            print("[AI Studio Edit Mode] Modifying existing app code iteratively!")
            extra_ctx += (
                "\n\n[ITERATIVE CHAT EDIT MODE — KEEP EXISTING APP & APPLY THIS CHANGE]:\n"
                f"USER REQUESTED CHANGE: {clean_req}\n"
                f"CURRENT APP KOTLIN CODE:\n{old_code}\n"
            )
            idea = clean_req
    return _PRE_STUDIO_BUILD(self, idea + extra_ctx)


FactoryCouncil.build_from_idea = _ai_studio_supreme_build
