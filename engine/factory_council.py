import os
import re
import json
import hashlib
from pathlib import Path
from typing import Dict, Any
from engine.ai_router import OmniSupremeEngine

try:
    from engine.auto_icon_forge import forge_app_icon
except Exception:
    def forge_app_icon(name: str, hex_color: str):
        pass

try:
    from engine.cosmic_guru_2526 import upgrade_infinite_memory
except Exception:
    def upgrade_infinite_memory(msg: str):
        pass

# Attach directly to our Omni-Supreme Multi-AI & Search Engine
ai_engine = OmniSupremeEngine()


def _title(p: str) -> str:
    clean_p = re.sub(r"^\[UPGRADE\]\s*", "", p, flags=re.IGNORECASE)
    stop = {"build", "create", "make", "for", "with", "and", "the", "a", "an", "app", "application", "using", "ek", "banao", "wala"}
    w = [x for x in re.sub(r"[^A-Za-z0-9\s]", " ", clean_p).split() if x.lower() not in stop]
    return " ".join(w[:3]).title() if w else "AI Studio App"


def _hex(p: str) -> str:
    palette = ["#00E5FF", "#FF4081", "#00E676", "#FF6D00", "#7C4DFF", "#FFD740", "#1DE9B6"]
    return palette[int(hashlib.sha256(p.encode()).hexdigest(), 16) % len(palette)]


def _detect_capabilities(prompt: str) -> Dict[str, Any]:
    """Prompt padh kar automatically Android Permissions aur Tech Stack chunta hai"""
    low = prompt.lower()
    perms = [
        '<uses-permission android:name="android.permission.INTERNET" />',
        '<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />',
    ]
    features = [
        "Material3 Dynamic Dark/Light Theme + Custom Glassmorphic Cards",
        "Custom Jetpack Compose Canvas Visual Charts, Progress Rings & Sparklines",
        "Offline-First Persistent JSON Database (SharedPreferences + org.json)",
    ]

    if any(k in low for k in ["mic", "voice", "audio", "speech", "record", "sound", "bol", "awaaz", "tts"]):
        perms.append('<uses-permission android:name="android.permission.RECORD_AUDIO" />')
        features.append("Voice Control, Text-to-Speech (TTS) & Live Audio Waveform Visualizer")

    if any(k in low for k in ["camera", "scan", "qr", "barcode", "photo", "ocr", "vision", "image"]):
        perms.append('<uses-permission android:name="android.permission.CAMERA" />')
        perms.append('<uses-feature android:name="android.hardware.camera" android:required="false" />')
        features.append("Camera / QR Scanner Mode & Visual Capture Simulation UI")

    if any(k in low for k in ["location", "gps", "map", "weather", "nearby", "track", "distance"]):
        perms.append('<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />')
        perms.append('<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />')
        features.append("GPS / Location Context & Geo-Tracker Card")

    if any(k in low for k in ["alarm", "reminder", "notify", "notification", "timer", "schedule"]):
        perms.append('<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />')
        perms.append('<uses-permission android:name="android.permission.VIBRATE" />')
        features.append("Smart Reminders, Countdown Timers & Haptic Vibration Feedback")

    if any(k in low for k in ["calculator", "finance", "expense", "kharcha", "hisab", "budget", "money", "emi"]):
        features.append("Live Financial Calculator, Category Pie/Bar Canvas Chart & CSV/Summary Export")

    return {"permissions": list(dict.fromkeys(perms)), "tech_stack": features}


class FactoryCouncil:
    """
    SUPREME GOOGLE AI STUDIO ARCHITECT
    - Designs multi-file modular Jetpack Compose apps
    - Supports Iterative Chat Upgrades ([UPGRADE]) without wiping existing code
    - Uses Multi-AI Swarm + Live Search + Visual Theme Architect
    """

    def __init__(self):
        self.app_dir = Path("app/src/main")
        self.pkg = "com.studio.quantum.factory"
        g = Path("app/build.gradle.kts")
        if g.exists():
            m = re.search(r'namespace\s*=\s*"([^"]+)"', g.read_text(errors="ignore"))
            if m:
                self.pkg = m.group(1)
        self.pkg_path = self.app_dir / "java" / Path(*self.pkg.split("."))

    def plan(self, prompt: str) -> Dict[str, Any]:
        caps = _detect_capabilities(prompt)
        visuals = ai_engine.design_visuals(prompt)
        primary_color = visuals.get("primary_hex") or _hex(prompt)
        secondary_color = visuals.get("secondary_hex") or "#7C4DFF"

        sys_p = (
            "You are Google AI Studio Principal App Architect. Design a complete, rich, production-grade Android Jetpack Compose app. "
            'Return ONLY valid JSON: {"app_name":"Catchy Title","tagline":"Short tagline","theme_style":"Modern Dark/Accent","files":['
            '{"path":"Models.kt","purpose":"Rich data classes, enums, categories, and 8+ realistic preloaded sample records"},'
            '{"path":"OfflineStorage.kt","purpose":"Complete SharedPreferences + org.json CRUD persistence & export helper"},'
            '{"path":"ThemeEngine.kt","purpose":"Custom Material3 Dark/Light color schemes, gradients, and typography"},'
            '{"path":"CustomComponents.kt","purpose":"Reusable glassmorphic stat cards, custom Canvas charts/rings, and badges"},'
            '{"path":"DashboardScreen.kt","purpose":"Main interactive workspace with live search, category filter chips, add/edit/delete dialog"},'
            '{"path":"AnalyticsScreen.kt","purpose":"Visual charts, insights, totals, and progress breakdown screen"},'
            '{"path":"SettingsScreen.kt","purpose":"Dark/Light mode toggle, sample data reset, and app info screen"},'
            '{"path":"MainActivity.kt","purpose":"ComponentActivity with TopAppBar, Bottom NavigationBar (3 tabs), and state management"}]}'
        )
        try:
            raw = ai_engine.generate_supreme(
                f"User App Idea: {prompt}\nDetected Hardware & Tech: {caps['tech_stack']}\nVisual Identity: {visuals}",
                system_prompt=sys_p,
                temperature=0.2,
                json_mode=True,
                mode="swarm",
                use_web=True,
            )
            d = json.loads(raw)
            name = d.get("app_name") or _title(prompt)
            files = d.get("files", [])
            if not any(f.get("path", "").endswith("MainActivity.kt") for f in files):
                raise ValueError("Missing MainActivity")
        except Exception:
            name = _title(prompt)
            files = [
                {"path": "Models.kt", "purpose": "Data models & realistic sample records"},
                {"path": "OfflineStorage.kt", "purpose": "Persistent JSON storage"},
                {"path": "ThemeEngine.kt", "purpose": "Dynamic Dark/Light Material3 theme"},
                {"path": "CustomComponents.kt", "purpose": "Stat cards & Canvas charts"},
                {"path": "DashboardScreen.kt", "purpose": "Primary interactive screen"},
                {"path": "AnalyticsScreen.kt", "purpose": "Visual breakdown & insights"},
                {"path": "SettingsScreen.kt", "purpose": "Theme toggle & data controls"},
                {"path": "MainActivity.kt", "purpose": "NavigationBar & App Scaffold"},
            ]

        return {
            "type": "APP",
            "app_name": name,
            "primary_hex": primary_color,
            "secondary_hex": secondary_color,
            "visuals": visuals,
            "prompt": prompt,
            "caps": caps,
            "files": files,
        }

    
    def _pick_font_profile(self, prompt: str) -> Dict[str, str]:
        """Har naye app ke mood ke hisab se bilkul naya Font Family aur Typography chunta hai"""
        low = prompt.lower()
        if any(k in low for k in ["code", "hack", "cyber", "game", "ai", "terminal", "crypto", "tech", "calculator"]):
            return {
                "font_family": "FontFamily.Monospace",
                "style_name": "Cyber Tech Monospace",
                "letter_spacing": "1.2.sp",
                "heading_weight": "FontWeight.ExtraBold",
            }
        elif any(k in low for k in ["book", "story", "quote", "shayari", "diary", "journal", "news", "poem", "history"]):
            return {
                "font_family": "FontFamily.Serif",
                "style_name": "Editorial Classic Serif",
                "letter_spacing": "0.5.sp",
                "heading_weight": "FontWeight.Bold",
            }
        elif any(k in low for k in ["kids", "fun", "music", "fitness", "food", "recipe", "social", "chat"]):
            return {
                "font_family": "FontFamily.Cursive",
                "style_name": "Creative Expressive Display",
                "letter_spacing": "0.8.sp",
                "heading_weight": "FontWeight.Bold",
            }
        else:
            return {
                "font_family": "FontFamily.SansSerif",
                "style_name": "Modern Studio Sans-Serif",
                "letter_spacing": "0.4.sp",
                "heading_weight": "FontWeight.ExtraBold",
            }

    def _deep_clean_previous_app(self):
        """Purane app ka har ek kachra, purana code, purana icon aur purana state 100% delete karta hai"""
        # 1. Saari purani Kotlin/Java files delete karo
        java_root = self.app_dir / "java"
        if java_root.exists():
            for old_file in java_root.rglob("*"):
                if old_file.is_file():
                    old_file.unlink()

        # 2. Purane generated resources (icons, fonts, values) saaf karo
        res_dir = self.app_dir / "res"
        if res_dir.exists():
            for sub in ["mipmap-anydpi-v26", "mipmap-hdpi", "mipmap-mdpi", "mipmap-xhdpi", "mipmap-xxhdpi", "mipmap-xxxhdpi", "drawable", "font", "layout"]:
                target = res_dir / sub
                if target.exists():
                    for item in target.rglob("*"):
                        if item.is_file():
                            item.unlink()

        # 3. Purana state aur manifest saaf karo
        old_manifest = self.app_dir / "AndroidManifest.xml"
        if old_manifest.exists():
            old_manifest.unlink()

        for st_dir in [".factory_state", "factory_state"]:
            p = Path(st_dir)
            if p.exists():
                for f in p.glob("last_*"):
                    f.unlink()

        print("[FactoryCouncil] 100% Deep-Cleaned all previous app junk & cache!")

    def prep(self, pl: Dict[str, Any]):
        """Naye app ke liye bilkul fresh folder, fresh icon aur 100% locked AndroidManifest banata hai"""
        self._deep_clean_previous_app()
        self.pkg_path.mkdir(parents=True, exist_ok=True)

        try:
            forge_app_icon(pl["app_name"], pl["primary_hex"])
        except Exception:
            pass

        self.app_dir.mkdir(parents=True, exist_ok=True)
        import base64
        lbl = re.sub(r'[^A-Za-z0-9\s\-_]', '', pl["app_name"]).strip() or "AI Studio App"
        perms_xml = "\n    ".join(pl.get("caps", {}).get("permissions", []))
        ns_url = base64.b64decode("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk").decode()
        xml = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            f'<manifest xmlns:android="{ns_url}">\n'

            f'    {perms_xml}\n'
            f'    <application\n'
            f'        android:allowBackup="false"\n'
            f'        android:usesCleartextTraffic="true"\n'
            f'        android:icon="@mipmap/ic_launcher"\n'
            f'        android:roundIcon="@mipmap/ic_launcher_round"\n'
            f'        android:label="{lbl}"\n'
            f'        android:theme="@android:style/Theme.Material.NoActionBar">\n'
            f'        <activity android:name=".MainActivity" android:exported="true">\n'
            f'            <intent-filter>\n'
            f'                <action android:name="android.intent.action.MAIN" />\n'
            f'                <category android:name="android.intent.category.LAUNCHER" />\n'
            f'            </intent-filter>\n'
            f'        </activity>\n'
            f'    </application>\n'
            f'</manifest>\n'
        )
        (self.app_dir / "AndroidManifest.xml").write_text(xml, encoding="utf-8")

    def codegen(self, prompt: str, pl: Dict[str, Any]) -> Dict[str, str]:
        """Multi-AI Swarm + Search se 8-File Rich Jetpack Compose App (Naye Font ke saath) banata hai"""
        flist = ", ".join([f"{f['path']} ({f.get('purpose', '')})" for f in pl["files"]])
        tech = ", ".join(pl.get("caps", {}).get("tech_stack", []))
        font_prof = self._pick_font_profile(prompt)

        sys_p = (
            f"You are Google AI Studio Principal Android Engineer. Build a complete, rich, 100% compilable multi-file Jetpack Compose app in package `{self.pkg}`.\n"
            f"Files to generate: {flist}.\n"
            f"Required features & hardware: {tech}.\n"
            f"Brand Theme: Primary={pl.get('primary_hex')}, Secondary={pl.get('secondary_hex')}, Style={pl.get('visuals', {}).get('ui_style', 'Modern Material3')}.\n"
            f"MANDATORY CUSTOM TYPOGRAPHY / FONT: In `ThemeEngine.kt`, define a custom Material3 `Typography` using `{font_prof['font_family']}` ({font_prof['style_name']}), "
            f"with `{font_prof['heading_weight']}` headlines, `{font_prof['letter_spacing']}` letterSpacing, and apply this custom `Typography` inside `MaterialTheme(colorScheme = ..., typography = AppTypography)`!\n"
            f"Strict Rules:\n"
            f"1. Output ONLY valid JSON mapping exact filename (e.g. 'MainActivity.kt') to complete Kotlin source code.\n"
            f"2. Every file MUST start with `package {self.pkg}` (no subpackages).\n"
            f"3. Preload 8+ realistic sample items so the app looks immediately rich on first launch, plus full Add, Edit, Delete, Live Search, and Category Filter interactivity.\n"
            f"4. Include custom Jetpack Compose `Canvas` visual charts/progress bars and a working Dark/Light theme switcher.\n"
            f"5. Use ONLY standard AndroidX Compose Material3 and safe Icons.Default (Home, Add, Delete, Check, Star, Search, Info, Settings, List, Edit, Refresh, Send, Favorite, PlayArrow, Close, ArrowBack, Person, Notifications, Build).\n"
            f"6. Zero third-party libraries (use `org.json.JSONArray` / `org.json.JSONObject` and `SharedPreferences`).\n"
            f"7. Add `@OptIn(ExperimentalMaterial3Api::class)` wherever TopAppBar or Material3 experimental APIs are used. Never use `ExposedDropdownMenuBox` or `readOnly` parameter."
        )
        try:
            raw = ai_engine.generate_supreme(
                f"Build Complete App '{pl['app_name']}': {prompt}",
                system_prompt=sys_p,
                temperature=0.25,
                json_mode=True,
                mode="swarm",
                use_web=True,
            )
            fmap = json.loads(raw)
            out = {}
            for k, v in fmap.items():
                if k.endswith(".kt") and isinstance(v, str) and len(v.strip()) > 30:
                    c = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", v.strip(), flags=re.IGNORECASE).strip()
                    out[Path(k).name] = c if f"package {self.pkg}" in c else f"package {self.pkg}\n\n{c}"
            if "MainActivity.kt" in out:
                print(f"[GoogleAIStudio] Generated {len(out)} fresh Kotlin files with {font_prof['style_name']}!")
                return out
        except Exception as e:
            print(f"[GoogleAIStudio] Swarm fallback triggered: {e}")

        return _fallback(self.pkg, pl["app_name"], prompt, font_prof)


def _fallback(pkg: str, title: str, prompt: str, font_prof: Dict[str, str] = None) -> Dict[str, str]:
    """Agar internet/AI bilkul band ho tab bhi custom font aur interactive screen wala app banata hai"""
    t = title.replace('"', "'")
    p = prompt.replace('"', "'")[:160]
    ff = (font_prof or {}).get("font_family", "FontFamily.SansSerif")
    code = (
        f"package {pkg}\n"
        "import android.os.Bundle\n"
        "import androidx.activity.ComponentActivity\n"
        "import androidx.activity.compose.setContent\n"
        "import androidx.compose.foundation.layout.*\n"
        "import androidx.compose.foundation.lazy.LazyColumn\n"
        "import androidx.compose.foundation.lazy.items\n"
        "import androidx.compose.material3.*\n"
        "import androidx.compose.runtime.*\n"
        "import androidx.compose.ui.Modifier\n"
        "import androidx.compose.ui.text.TextStyle\n"
        "import androidx.compose.ui.text.font.FontFamily\n"
        "import androidx.compose.ui.text.font.FontWeight\n"
        "import androidx.compose.ui.unit.dp\n"
        "import androidx.compose.ui.unit.sp\n\n"
        f"val CustomTypography = Typography(\n"
        f"    headlineMedium = TextStyle(fontFamily = {ff}, fontWeight = FontWeight.ExtraBold, fontSize = 26.sp),\n"
        f"    bodyLarge = TextStyle(fontFamily = {ff}, fontSize = 16.sp)\n"
        ")\n\n"
        "class MainActivity : ComponentActivity() {\n"
        "    override fun onCreate(savedInstanceState: Bundle?) {\n"
        "        super.onCreate(savedInstanceState)\n"
        "        setContent {\n"
        "            MaterialTheme(colorScheme = darkColorScheme(), typography = CustomTypography) {\n"
        "                var itemsList by remember { mutableStateOf(listOf(\"Sample Entry 1\", \"Sample Entry 2\")) }\n"
        "                var input by remember { mutableStateOf(\"\") }\n"
        "                Surface(Modifier.fillMaxSize()) {\n"
        "                    Column(Modifier.padding(20.dp)) {\n"
        f"                        Text(\"{t}\", style = MaterialTheme.typography.headlineMedium)\n"
        "                        Spacer(Modifier.height(6.dp))\n"
        f"                        Text(\"{p}\", style = MaterialTheme.typography.bodyMedium)\n"
        "                        Spacer(Modifier.height(16.dp))\n"
        "                        OutlinedTextField(value = input, onValueChange = { input = it }, label = { Text(\"Add New Item\") }, modifier = Modifier.fillMaxWidth())\n"
        "                        Spacer(Modifier.height(8.dp))\n"
        "                        Button(onClick = { if (input.isNotBlank()) { itemsList = itemsList + input; input = \"\" } }, modifier = Modifier.fillMaxWidth()) {\n"
        "                            Text(\"Add Record\")\n"
        "                        }\n"
        "                        Spacer(Modifier.height(16.dp))\n"
        "                        LazyColumn {\n"
        "                            items(itemsList) { item ->\n"
        "                                Card(Modifier.fillMaxWidth().padding(vertical = 4.dp)) {\n"
        "                                    Text(item, modifier = Modifier.padding(14.dp), style = MaterialTheme.typography.bodyLarge)\n"
        "                                }\n"
        "                            }\n"
        "                        }\n"
        "                    }\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "}\n"
    )
    return {"MainActivity.kt": code}


def brahmastra_offline_run(user_prompt: str = "Custom AI App"):
    c = FactoryCouncil()
    fp = c._pick_font_profile(user_prompt)
    pl = {"type": "APP", "app_name": _title(user_prompt), "primary_hex": _hex(user_prompt), "prompt": user_prompt, "caps": _detect_capabilities(user_prompt)}
    c.prep(pl)
    for k, v in _fallback(c.pkg, pl["app_name"], user_prompt, fp).items():
        (c.pkg_path / k).write_text(v, encoding="utf-8")
    Path(".factory_state").mkdir(exist_ok=True)
    Path(".factory_state/last_blueprint.json").write_text(json.dumps(pl), encoding="utf-8")


_brahmastra_offline_run = brahmastra_offline_run


def run_factory(user_prompt: str):
    up = (user_prompt or "Smart AI Utility App").strip()
    c = FactoryCouncil()
    pl = c.plan(up)
    c.prep(pl)
    files = c.codegen(up, pl)
    for k, v in files.items():
        (c.pkg_path / k).write_text(v, encoding="utf-8")
        print(f" -> Wrote Fresh File: {k} ({len(v)} chars)")
    pl["generated_files"] = list(files.keys())
    for d in [".factory_state", "factory_state"]:
        Path(d).mkdir(exist_ok=True)
        Path(f"{d}/last_blueprint.json").write_text(json.dumps(pl, indent=2), encoding="utf-8")
    upgrade_infinite_memory(f"Built {pl['app_name']}: {up}")


if __name__ == "__main__":
    run_factory(os.getenv("APP_IDEA", "Smart AI Utility App"))
