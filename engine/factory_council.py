import json, os, re, hashlib
from pathlib import Path
from typing import Dict, Any
from engine.auto_icon_forge import forge_app_icon
from engine.ai_router import QuantumAIRoot
from engine.cosmic_guru_2526 import upgrade_infinite_memory
ai_engine = QuantumAIRoot()


def _title(p: str) -> str:
    stop = {"build", "create", "make", "for", "with", "and", "the", "a", "an", "app", "application", "using"}
    w = [x for x in re.sub(r"[^A-Za-z0-9\s]", " ", p).split() if x.lower() not in stop]
    return " ".join(w[:3]).title() if w else "AI Studio App"


def _hex(p: str) -> str:
    c = ["#00E5FF", "#FF4081", "#00E676", "#FF6D00", "#7C4DFF", "#FFD740"]
    return c[int(hashlib.sha256(p.encode()).hexdigest(), 16) % len(c)]


def _detect_capabilities(prompt: str) -> Dict[str, Any]:
    low = prompt.lower()
    perms = ['<uses-permission android:name="android.permission.INTERNET" />']
    features = []
    if any(k in low for k in ["mic", "voice", "audio", "speech", "record", "sound"]):
        perms.append('<uses-permission android:name="android.permission.RECORD_AUDIO" />')
        features.append("Microphone / Audio Waveform UI & Voice Control")
    if any(k in low for k in ["camera", "scan", "qr", "barcode", "photo", "ocr", "vision"]):
        perms.append('<uses-permission android:name="android.permission.CAMERA" />')
        perms.append('<uses-feature android:name="android.hardware.camera" android:required="false" />')
        features.append("Camera / Scanner Mode & Visual Capture UI")
    if any(k in low for k in ["location", "gps", "map", "weather", "nearby"]):
        perms.append('<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />')
        features.append("Location / Geo Context Display")
    features.append("Custom Material3 Dark/Light Theme + Canvas Visual Charts + Offline JSON Storage")
    return {"permissions": perms, "tech_stack": features}


class FactoryCouncil:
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
        guru_theme = {}
        try:
            guru_theme = run_cosmic_guru(prompt) or {}
        except Exception:
            pass
        primary_color = guru_theme.get("primary_hex") or _hex(prompt)

        sys_p = (
            "You are Google AI Studio App Architect. Analyze user prompt for UI, theme, colors, display widgets, and hardware features. "
            'Return ONLY JSON: {"app_name":"Title","theme_style":"Modern Dark/Accent","files":['
            '{"path":"Models.kt","purpose":"Data classes, enums, and realistic preloaded sample records"},'
            '{"path":"OfflineStorage.kt","purpose":"SharedPreferences org.json persistence manager"},'
            '{"path":"ThemeComponents.kt","purpose":"Custom Material3 cards, Canvas charts/bars, and status badges"},'
            '{"path":"DashboardScreen.kt","purpose":"Rich interactive primary screen with search, filters, and live actions"},'
            '{"path":"DetailScreen.kt","purpose":"Analytics, breakdown summary, and settings/theme toggle screen"},'
            '{"path":"MainActivity.kt","purpose":"ComponentActivity with dynamic MaterialTheme, TopAppBar, and NavigationBar"}]}'
        )
        try:
            d = json.loads(ai_engine.generate(f"Prompt: {prompt}\nDetected Tech: {caps['tech_stack']}\nTheme: {guru_theme}", system_prompt=sys_p, temperature=0.2, json_mode=True))
            name = d.get("app_name") or _title(prompt)
            files = d.get("files", [])
            if not any(f.get("path", "").endswith("MainActivity.kt") for f in files):
                raise ValueError()
        except Exception:
            name = _title(prompt)
            files = [
                {"path": "Models.kt", "purpose": "Models & realistic sample data"},
                {"path": "OfflineStorage.kt", "purpose": "Offline JSON storage"},
                {"path": "ThemeComponents.kt", "purpose": "Custom Material3 cards & Canvas charts"},
                {"path": "DashboardScreen.kt", "purpose": "Main interactive screen"},
                {"path": "DetailScreen.kt", "purpose": "Analytics & summary screen"},
                {"path": "MainActivity.kt", "purpose": "Scaffold & NavigationBar"},
            ]
        return {"type": "APP", "app_name": name, "primary_hex": primary_color, "guru": guru_theme, "prompt": prompt, "caps": caps, "files": files}

    def prep(self, pl: Dict[str, Any]):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.rglob("*.kt"):
            f.unlink()
        try:
            forge_app_icon(pl["app_name"], pl["primary_hex"])
        except Exception:
            pass
        self.app_dir.mkdir(parents=True, exist_ok=True)
        lbl = pl["app_name"].replace('"', "")
        perms_xml = "\n    ".join(pl.get("caps", {}).get("permissions", []))
        xml = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<manifest xmlns:android="http://android.com">\n'
            f'    {perms_xml}\n'
            f'    <application android:allowBackup="false" android:usesCleartextTraffic="true" android:icon="@mipmap/ic_launcher" '
            f'android:roundIcon="@mipmap/ic_launcher_round" android:label="{lbl}" '
            'android:theme="@android:style/Theme.Material.NoActionBar">\n'
            '        <activity android:name=".MainActivity" android:exported="true"><intent-filter>'
            '<action android:name="android.intent.action.MAIN" />'
            '<category android:name="android.intent.category.LAUNCHER" />'
            '</intent-filter></activity>\n    </application>\n</manifest>\n'
        )
        (self.app_dir / "AndroidManifest.xml").write_text(xml, encoding="utf-8")

    def codegen(self, prompt: str, pl: Dict[str, Any]) -> Dict[str, str]:
        flist = ", ".join([f"{f['path']} ({f.get('purpose','')})" for f in pl["files"]])
        tech = ", ".join(pl.get("caps", {}).get("tech_stack", []))
        sys_p = (
            f"You are Google AI Studio Principal Android Engineer. Generate a complete, rich, 100% compilable multi-file Jetpack Compose app in package `{self.pkg}`.\n"
            f"Files to generate: {flist}.\nRequired features & tech: {tech}.\nTheme Accent: {pl.get('primary_hex')}.\n"
            f"Strict Rules: Output ONLY valid JSON mapping filename to Kotlin source. Every file starts with `package {self.pkg}` (no subpackages). "
            "Include realistic preloaded sample items so the app looks immediately rich on first launch, plus full add/edit/delete/filter interactivity, custom Canvas visual progress/charts, and Dark/Light theme toggle. "
            "Use ONLY standard AndroidX Compose Material3 and Icons.Default (Home, Add, Delete, Check, Star, Search, Info, Settings, List, Edit, Refresh, Send, Favorite, PlayArrow). "
            "No third-party libraries (use org.json.JSONArray/JSONObject). Add @OptIn(ExperimentalMaterial3Api::class) where needed."
            "Avoid ExposedDropdownMenuBox and never use readOnly parameter; use FilterChip or clickable Row for category selection."

        )
        try:
            fmap = json.loads(ai_engine.generate(f"Build App '{pl['app_name']}': {prompt}", system_prompt=sys_p, temperature=0.25, json_mode=True))
            out = {}
            for k, v in fmap.items():
                if k.endswith(".kt") and isinstance(v, str):
                    c = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", v.strip(), flags=re.IGNORECASE).strip()
                    out[Path(k).name] = c if f"package {self.pkg}" in c else f"package {self.pkg}\n\n{c}"
            if "MainActivity.kt" in out:
                print(f"[GoogleAIStudio] Generated {len(out)} connected modular Kotlin files!")
                return out
        except Exception as e:
            print(f"[GoogleAIStudio] Fallback: {e}")
        return _fallback(self.pkg, pl["app_name"], prompt)


def _fallback(pkg: str, title: str, prompt: str) -> Dict[str, str]:
    t, p = title.replace('"', "'"), prompt.replace('"', "'")[:120]
    code = (
        f"package {pkg}\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\n"
        "import androidx.activity.compose.setContent\nimport androidx.compose.foundation.layout.*\n"
        "import androidx.compose.material3.*\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\n"
        "class MainActivity : ComponentActivity() {\n  override fun onCreate(savedInstanceState: Bundle?) {\n"
        f'    super.onCreate(savedInstanceState)\n    setContent {{ MaterialTheme(colorScheme = darkColorScheme()) {{ '
        f'Surface(Modifier.fillMaxSize()) {{ Column(Modifier.padding(20.dp)) {{ '
        f'Text("{t}", style = MaterialTheme.typography.headlineMedium); Spacer(Modifier.height(12.dp)); Text("{p}") '
        "}} }} }} }\n  }\n}\n"
    )
    return {"MainActivity.kt": code}


def brahmastra_offline_run(user_prompt: str = "Custom AI App"):
    c = FactoryCouncil()
    pl = {"type": "APP", "app_name": _title(user_prompt), "primary_hex": _hex(user_prompt), "prompt": user_prompt, "caps": _detect_capabilities(user_prompt)}
    c.prep(pl)
    for k, v in _fallback(c.pkg, pl["app_name"], user_prompt).items():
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
        print(f" -> Wrote {k} ({len(v)} chars)")
    pl["generated_files"] = list(files.keys())
    for d in [".factory_state", "factory_state"]:
        Path(d).mkdir(exist_ok=True)
        Path(f"{d}/last_blueprint.json").write_text(json.dumps(pl, indent=2), encoding="utf-8")
    upgrade_infinite_memory(f"Built {pl['app_name']}: {up}")


if __name__ == "__main__":
    run_factory(os.getenv("APP_IDEA", "Smart AI Utility App"))
