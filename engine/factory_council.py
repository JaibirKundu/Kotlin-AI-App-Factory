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
        self.pkg_name = "com.kalki.aifactory.app"
        self.pkg_path = self.app_dir / "java/com/kalki/aifactory/app"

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
