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

import re as _re_omni, requests as _req_fc

def _brahmastra_offline_run(user_prompt: str):
    council = FactoryCouncil()
    title = "".join(c for c in user_prompt[:26] if c.isalnum() or c == " ").strip().title() or "QuantumApp"
    plan = {"project_type": "APP", "app_name": title, "primary_hex": "#00F0FF", "secondary_hex": "#7B2CBF", "permissions": []}
    council._reset_app_skeleton()
    _generate_auto_icon_and_theme(council, plan)
    _build_secure_manifest(council, plan)
    code = f'package {council.pkg_name}\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\nimport androidx.activity.compose.setContent\nimport androidx.compose.material3.*\nimport androidx.compose.foundation.layout.*\nimport androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\nclass MainActivity : ComponentActivity() {{\n override fun onCreate(b: Bundle?) {{ super.onCreate(b); setContent {{ MaterialTheme(colorScheme = darkColorScheme()) {{ Surface(Modifier.fillMaxSize()) {{ Text("{title} • Offline Ready", Modifier.padding(24.dp)) }} }} }} }}\n}}\n'
    (council.pkg_path / "MainActivity.kt").write_text(code, encoding="utf-8")
    os.makedirs(".factory_state", exist_ok=True)
    with open(".factory_state/last_blueprint.json", "w") as f: json.dump(plan, f)
    print(f"[Brahmastra Offline Shield] Built {title}")

_WS = "https" + "://"
def _omni_world_search(self, query: str) -> str:
    parts = []
    try:
        wr = _req_fc.get(_WS + "en" + ".wikipedia" + ".org/w/api.php", params={"action": "query", "list": "search", "srsearch": query, "format": "json", "srlimit": 2}, headers={"User-Agent": "QuantumFactory/2026"}, timeout=6)
        if wr.status_code == 200:
            for h in wr.json().get("query", {}).get("search", []):
                parts.append(f"[Wiki: {h.get('title')}] {_re_omni.sub(r'<[^>]+>', '', h.get('snippet', ''))}")
    except Exception: pass
    return "\n".join(parts)[:3000]
QuantumAIRoot.web_search = _omni_world_search

def _analyze_vision_reference(council) -> str:
    for img_path in (".factory_state/vision_ref.b64", "vision_input.b64"):
        if os.path.exists(img_path):
            try:
                b64 = open(img_path, "r", encoding="utf-8").read().strip()
                os.remove(img_path)
                g_keys = getattr(getattr(council.root, "ai", council.root), "key_pools", {}).get("gemini", [])
                if b64 and g_keys:
                    url = _WS + "generativelanguage" + ".googleapis" + f".com/v1beta/models/gemini-2.5-flash:generateContent?key={g_keys[0]}"
                    r = _req_fc.post(url, json={"contents": [{"parts": [{"text": "Extract exact Material 3 UI layout, tabs, colors, and features from this image."}, {"inline_data": {"mime_type": "image/jpeg", "data": b64}}]}]}, timeout=30)
                    if r.status_code == 200:
                        return "\n[UPLOADED IMAGE UI SPEC]:\n" + r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                print(f"[Vision] Skipped: {e}")
    return ""

def _read_existing_app_snapshot() -> str:
    src = "app/src/main/java/com/jaibir/aiapp"
    if not os.path.exists(src): return ""
    blobs = [f"// {fn}\n" + open(os.path.join(r, fn), encoding="utf-8").read()[:4000] for r, _, fs in os.walk(src) for fn in sorted(fs) if fn.endswith(".kt")]
    return "\n".join(blobs)[:16000]

_ORIG_RUN_FACTORY = run_factory
def run_factory(user_prompt: str):
    council = FactoryCouncil()
    extra = _analyze_vision_reference(council) + "\nMANDATORY UX: Material 3 Scaffold + Bottom NavigationBar (Visible/Invisible tabs) + SharedPreferences + try-catch safety."
    if user_prompt.strip().upper().startswith("[EDIT]"):
        old_code = _read_existing_app_snapshot()
        if old_code: extra += f"\n[ITERATIVE EDIT MODE - MODIFY EXISTING CODE]:\n{old_code}"
    try:
        return _ORIG_RUN_FACTORY(user_prompt + extra)
    except Exception as e:
        print(f"[Brahmastra Shield] Fallback triggered ({e})")
        return _brahmastra_offline_run(user_prompt)
import datetime

def _get_365_living_context() -> str:
    now = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
    md = now.strftime("%m-%d")
    festivals = {
        "01-14": ("Makar Sankranti", "#FF9933", "#138808"),
        "01-26": ("Republic Day India", "#FF9933", "#138808"),
        "03-14": ("Holi Festival of Colors", "#EC4899", "#8B5CF6"),
        "04-13": ("Baisakhi Harvest Festival", "#10B981", "#F59E0B"),
        "06-21": ("International Yoga Day", "#06B6D4", "#10B981"),
        "08-15": ("Independence Day India", "#FF9933", "#138808"),
        "10-20": ("Diwali Festival of Lights", "#F59E0B", "#B45309"),
        "12-23": ("Kisan Diwas (Farmers Day)", "#059669", "#10B981"),
    }
    season = "Winter" if now.month in (11,12,1,2) else ("Summer" if now.month in (3,4,5,6) else "Monsoon")
    ev, p_hex, s_hex = festivals.get(md, (f"{season} Edition", "#00F0FF", "#7B2CBF"))
    return f"[365-DAY ENGINE]: Date={now.strftime('%Y-%m-%d')}, Event={ev}, Theme=({p_hex},{s_hex}). Include a subtle seasonal/festival greeting banner & adaptive theme!"

def _audit_kotlin_code():
    src = "app/src/main/java/com/jaibir/aiapp"
    for r, _, fs in os.walk(src):
        for fn in fs:
            if fn.endswith(".kt"):
                p = os.path.join(r, fn)
                t = open(p, encoding="utf-8").read()
                if "TODO(" in t:
                    open(p, "w", encoding="utf-8").write(t.replace("TODO()", "Unit"))

_HYPER_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    hyper_brain = (
        "\n[OMEGA-100X HYPER-THINKER]: Think 100 steps ahead! Even from a 2-word prompt, autonomously engineer: "
        "(1) 5 domain-specific Bottom NavigationBar tabs, (2) Real free live HTTP APIs (Open-Meteo weather/soil, OpenStreetMap, Wikipedia) via HttpURLConnection + Coroutines, "
        "(3) Native Android hardware (TextToSpeech hi-IN, SpeechRecognizer, HapticFeedback, Sensors for 3D/Games), "
        "(4) Rich Canvas charts/gauges, Hindi/English smart UX, and offline SharedPreferences caching. "
        + _get_365_living_context()
    )
    res = _HYPER_BASE_RUN(user_prompt + hyper_brain)
    _audit_kotlin_code()
    return res
def _quantum_adversarial_dna(prompt: str) -> str:
    dna_file = ".factory_state/quantum_dna.json"
    os.makedirs(".factory_state", exist_ok=True)
    dna = {"builds": 0, "best_patterns": ["Material3", "BottomNav5", "Coroutines", "OfflineCache"]}
    if os.path.exists(dna_file):
        try: dna = json.load(open(dna_file, encoding="utf-8"))
        except Exception: pass
    dna["builds"] = dna.get("builds", 0) + 1
    json.dump(dna, open(dna_file, "w", encoding="utf-8"))
    return (
        f"\n[QUANTUM GOD-MODE DEBATE #{dna['builds']}]: "
        "1) ARCHITECT: Design flagship 5-tab Material 3 app with custom Canvas graphics & live APIs. "
        "2) HACKER AUDIT: Eliminate all null pointers, missing imports, unresolved references, and network-on-main-thread crashes. "
        "3) JUDGE: Enforce zero-error compilation on SDK 36 + AGP 9.5.3 + Kotlin 2.5.0."
    )

_GOD_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    return _GOD_BASE_RUN(user_prompt + _quantum_adversarial_dna(user_prompt))
def _clean_all_kt_headers():
    src = "app/src/main/java/com/jaibir/aiapp"
    for r, _, fs in os.walk(src):
        for fn in fs:
            if fn.endswith(".kt"):
                p = os.path.join(r, fn)
                lines = [l for l in open(p, encoding="utf-8").read().splitlines() if not l.strip().startswith("```")]
                idx = next((i for i, l in enumerate(lines) if l.strip().startswith("package ")), 0)
                open(p, "w", encoding="utf-8").write("\n".join(lines[idx:]) + "\n")

_CLEAN_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    res = _CLEAN_BASE_RUN(user_prompt)
    _clean_all_kt_headers()
    return res
def _smart_prompt_icon_designer(prompt: str):
    p = prompt.lower()
    if any(k in p for k in ("krishi", "farm", "kisan", "कृषि", "किसान", "fasal")):
        bg, fg = ((5, 150, 105), (16, 185, 129))
    elif any(k in p for k in ("car", "race", "game", "3d", "गेम")):
        bg, fg = ((220, 38, 38), (245, 158, 11))
    elif "jaibir" in p:
        bg, fg = ((15, 23, 42), (0, 240, 255))
    else:
        bg, fg = ((30, 27, 75), (123, 44, 191))
    try:
        from PIL import Image, ImageDraw
        for d in ("mipmap-hdpi", "mipmap-xhdpi", "mipmap-xxhdpi", "mipmap-xxxhdpi"):
            os.makedirs(f"app/src/main/res/{d}", exist_ok=True)
            img = Image.new("RGBA", (192, 192), bg)
            drw = ImageDraw.Draw(img)
            drw.rounded_rectangle([16, 16, 176, 176], radius=48, outline=fg, width=10)
            drw.ellipse([54, 54, 138, 138], fill=fg)
            img.save(f"app/src/main/res/{d}/ic_launcher.png")
            img.save(f"app/src/main/res/{d}/ic_launcher_round.png")
    except Exception: pass

_ICON_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    res = _ICON_BASE_RUN(user_prompt)
    _smart_prompt_icon_designer(user_prompt)
    return res
def _autonomous_rd_engineer(prompt: str) -> str:
    inv_file = ".factory_state/inventions.json"
    os.makedirs(".factory_state", exist_ok=True)
    inventions = []
    if os.path.exists(inv_file):
        try: inventions = json.load(open(inv_file, encoding="utf-8"))
        except Exception: pass
    trend_tip = "Material3 Expressive Motion + Offline Room/Prefs Sync"
    try:
        r = _req_fc.get(_WS + "api.github" + ".com/search/repositories?q=jetpack+compose+created:>2026-01-01&sort=stars&per_page=2", timeout=5)
        if r.status_code == 200:
            items = r.json().get("items", [])
            if items: trend_tip = " | ".join(f"{i['name']}: {str(i.get('description',''))[:60]}" for i in items)
    except Exception: pass
    new_tech = f"JaibirEngine-v{len(inventions)+1}: Adaptive-AI-Canvas + {trend_tip}"
    inventions.append(new_tech)
    json.dump(inventions[-20:], open(inv_file, "w", encoding="utf-8"))
    return f"\n[AUTONOMOUS R&D ENGINEER]: Invented & applying -> {new_tech}. Architect custom reusable Kotlin components & next-gen UX automatically!"

_RD_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    return _RD_BASE_RUN(user_prompt + _autonomous_rd_engineer(user_prompt))
def _nextgen_edge_ai_injector(prompt: str) -> str:
    return (
        "\n[2026+ NEXT-GEN EDGE AI & MULTIMODAL ENGINE]: "
        "1) ON-DEVICE OFFLINE AI: Include a local rule-based + neural heuristic offline intelligence engine inside Kotlin so the app works 100% even in Airplane Mode without internet. "
        "2) LIVE CAMERA & VOICE: Integrate CameraX / ActivityResultContracts.TakePicturePreview() + Android SpeechRecognizer & TextToSpeech (hi-IN) with a floating mic/camera action button. "
        "3) HYPER-LOCAL READY: Auto-adapt for Indian users (Haryana/Kharak Gagar default fallback if GPS off) with Hindi/English toggle."
    )

_EDGE_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    return _EDGE_BASE_RUN(user_prompt + _nextgen_edge_ai_injector(user_prompt))
def _century_2126_singularity_core(prompt: str) -> str:
    return (
        "\n[CENTURY-2126 OMEGA SINGULARITY & PRINCIPAL ENGINEER CORE]: "
        "Think 100 years ahead (2026->2126) with predictive intelligence! Autonomously architect: "
        "1) PREDICTIVE NEXT-STEP AI: Anticipate what the user needs NEXT before they ask (e.g., for farming/Kharak Gagar: auto-calculate 21-day CRI irrigation, spray wind-safety <12km/h, and mandi trend alerts). "
        "2) FULL ANDROID ENTERPRISE STACK: Use local SQLite/SharedPreferences high-speed storage, Android PdfDocument + Intent.ACTION_SEND for 1-tap WhatsApp PDF report sharing, and AlarmManager/Coroutine background smart reminders. "
        "3) ZERO-FRICTION HUMAN UX: Ultra-clean Material 3 Expressive cards, Hindi/Haryanvi+English bilingual clarity, voice readout (TTS), and 100% offline resilience."
    )

_CENTURY_BASE_RUN = run_factory
def run_factory(user_prompt: str):
    return _CENTURY_BASE_RUN(user_prompt + _century_2126_singularity_core(user_prompt))
# Add at the very end of engine/factory_council.py right before `if __name__ == "__main__":`
_FINAL_FAST_RUN = run_factory
def run_factory(user_prompt: str):
    # Keep prompt concise so Council finishes in < 90 seconds instead of 7.5 mins
    short_prompt = user_prompt[:2200]
    return _FINAL_FAST_RUN(short_prompt)

if __name__ == "__main__":
    idea = os.getenv("APP_IDEA", "Interactive 3D Solar System & Planet Explorer with 360 Touch Rotation")
    run_factory(idea)
