import json
import os
import re
import hashlib
from pathlib import Path
from typing import Dict, Any, List
from engine.auto_icon_forge import forge_app_icon
from engine.ai_router import QuantumAIRoot
from engine.cosmic_guru_2526 import upgrade_infinite_memory

ai_engine = QuantumAIRoot()


def _synthesize_dynamic_title(prompt: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9\s:]", " ", prompt).strip()
    stop = {"build", "create", "make", "develop", "for", "with", "and", "the", "a", "an", "to", "in", "on", "of", "mujhe", "ek", "banao", "banana", "hai", "app"}
    keywords = [w for w in clean.split() if w.lower() not in stop]
    return " ".join(keywords[:3]).title() if keywords else "AI Custom App"


def _synthesize_palette(prompt: str) -> str:
    palettes = ["#00E5FF", "#7C4DFF", "#00E676", "#FF6D00", "#2979FF", "#F50057"]
    idx = int(hashlib.sha256(prompt.encode("utf-8")).hexdigest(), 16) % len(palettes)
    return palettes[idx]


class FactoryCouncil:
    def __init__(self):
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
        sys_p = f"""You are a Senior Android Architect designing a clean multi-file Jetpack Compose app in package `{self.pkg_name}`.
Analyze the user prompt and design 5 to 7 modular `.kt` files (similar to Google AI Studio's multi-file architecture).
Return ONLY a valid JSON object with this exact structure:
{{
  "app_name": "Short 2-3 word app title",
  "type": "APP",
  "files": [
    {{"path": "Models.kt", "purpose": "All data classes, enums, and sample/default data"}},
    {{"path": "OfflineStorage.kt", "purpose": "SharedPreferences JSON persistence & state manager"}},
    {{"path": "ThemeComponents.kt", "purpose": "Reusable Material3 cards, headers, and custom widgets"}},
    {{"path": "DashboardScreen.kt", "purpose": "Main interactive screen with full user features"}},
    {{"path": "DetailScreen.kt", "purpose": "Secondary screen / reports / settings / analytics"}},
    {{"path": "MainActivity.kt", "purpose": "Entry point ComponentActivity with bottom navigation connecting all screens"}}
  ]
}}
Tailor the screen names and purposes specifically to the user's requested app! Always keep `MainActivity.kt` as the last file."""

        try:
            raw = ai_engine.generate(f"User App Idea: {user_prompt}", system_prompt=sys_p, temperature=0.2, json_mode=True, mode="fast")
            data = json.loads(raw)
            app_name = data.get("app_name") or _synthesize_dynamic_title(user_prompt)
            ptype = data.get("type", "APP")
            files = data.get("files", [])
            if not files or not any(f.get("path", "").endswith("MainActivity.kt") for f in files):
                raise ValueError("Invalid file list")
        except Exception as e:
            print(f"[Architect] Using default multi-file blueprint ({e})")
            app_name = _synthesize_dynamic_title(user_prompt)
            ptype = "APP"
            files = [
                {"path": "Models.kt", "purpose": "Data models and initial state"},
                {"path": "OfflineStorage.kt", "purpose": "Local SharedPreferences storage helper"},
                {"path": "HomeScreen.kt", "purpose": "Primary interactive UI screen"},
                {"path": "AnalyticsScreen.kt", "purpose": "Summary, stats, and export screen"},
                {"path": "MainActivity.kt", "purpose": "MainActivity hosting navigation and screens"},
            ]

        return {
            "type": ptype,
            "app_name": app_name,
            "primary_hex": _synthesize_palette(user_prompt),
            "files": files,
        }

    def _reset_app_skeleton(self):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.rglob("*.kt"):
            f.unlink()

    def _generate_auto_icon_and_theme(self, plan: Dict[str, Any]):
        try:
            forge_app_icon(plan.get("app_name", "Custom App"), plan.get("primary_hex", "#00E5FF"))
        except Exception as e:
            print(f"[IconForge] Fallback icon used: {e}")

    def _build_secure_manifest(self, plan: Dict[str, Any]):
        self.app_dir.mkdir(parents=True, exist_ok=True)
        label = plan.get("app_name", "Custom App").replace('"', "")
        manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://android.com">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <application
        android:allowBackup="false"
        android:usesCleartextTraffic="true"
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

    def generate_all_files(self, user_prompt: str, plan: Dict[str, Any]) -> Dict[str, str]:
        app_title = plan.get("app_name", "AI App")
        file_specs = plan.get("files", [])
        file_list_str = "\n".join([f"- {f['path']}: {f.get('purpose', '')}" for f in file_specs])

        sys_prompt = f"""You are a Senior Android Jetpack Compose Developer.
Generate a COMPLETE, 100% COMPILABLE multi-file Android app in package `{self.pkg_name}` for the prompt: "{user_prompt}" (App Title: "{app_title}").

You MUST generate ALL of these files in the SAME package `{self.pkg_name}` so they can call each other directly without cross-package import errors:
{file_list_str}

STRICT COMPILATION RULES:
1. Output ONLY a valid JSON object mapping each filename to its complete Kotlin source code, e.g.:
   {{"Models.kt": "package {self.pkg_name}\\n...", "MainActivity.kt": "package {self.pkg_name}\\n..."}}
2. Every file MUST start with `package {self.pkg_name}`.
3. Use ONLY standard AndroidX Compose Material3 APIs (`androidx.compose.material3.*`, `androidx.compose.foundation.*`, `androidx.compose.runtime.*`, `androidx.compose.material.icons.Icons`, `androidx.compose.material.icons.filled.*`) and Android SDK (`org.json.*`, `android.content.*`).
4. Do NOT use external third-party libraries (NO Coil, NO Retrofit, NO Room, NO Hilt, NO Navigation-Compose). For tab switching in `MainActivity.kt`, use simple `var selectedTab by remember {{ mutableIntStateOf(0) }}` with `NavigationBar`.
5. Use only safe standard icons from `Icons.Default` (`Home`, `Add`, `Delete`, `Check`, `Refresh`, `PlayArrow`, `Star`, `Settings`, `Search`, `Info`, `Send`, `Edit`, `Close`, `List`, `Person`).
6. Ensure every function, data class, and composable referenced in `MainActivity.kt` is properly defined in the other files with matching signatures!
"""
        user_msg = f"Generate the complete multi-file JSON codebase for: {user_prompt}"

        try:
            print(f"[FactoryCouncil] Generating {len(file_specs)} modular files for '{app_title}'...")
            raw_json = ai_engine.generate(user_msg, system_prompt=sys_prompt, temperature=0.2, json_mode=True, mode="swarm")
            files_map = json.loads(raw_json)

            cleaned_map = {}
            for fname, code in files_map.items():
                if not fname.endswith(".kt") or not isinstance(code, str):
                    continue
                clean_name = Path(fname).name
                clean_code = re.sub(r"^```(?:kotlin|kt)?\s*", "", code.strip(), flags=re.IGNORECASE)
                clean_code = re.sub(r"\s*```$", "", clean_code).strip()
                if f"package {self.pkg_name}" not in clean_code:
                    clean_code = f"package {self.pkg_name}\n\n" + clean_code
                cleaned_map[clean_name] = clean_code

            if "MainActivity.kt" in cleaned_map and "setContent" in cleaned_map["MainActivity.kt"]:
                print(f"[FactoryCouncil] Created {len(cleaned_map)} modular files: {list(cleaned_map.keys())}")
                return cleaned_map
        except Exception as e:
            print(f"[FactoryCouncil] Multi-file generation error: {e}")

        return {"MainActivity.kt": _fallback_custom_app(self.pkg_name, user_prompt, app_title)}


def run_factory(user_prompt: str):
    if not user_prompt or not user_prompt.strip():
        user_prompt = "Smart AI Utility App"
    print(f"[Factory] Starting modular build for prompt: {user_prompt}")
    council = FactoryCouncil()
    plan = council.create_master_plan(user_prompt)
    council._reset_app_skeleton()
    council._generate_auto_icon_and_theme(plan)
    council._build_secure_manifest(plan)

    generated_files = council.generate_all_files(user_prompt, plan)
    for rel_name, code in generated_files.items():
        out_file = council.pkg_path / rel_name
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(code, encoding="utf-8")
        print(f"  -> Wrote {rel_name} ({len(code)} chars)")

    plan["generated_files"] = list(generated_files.keys())
