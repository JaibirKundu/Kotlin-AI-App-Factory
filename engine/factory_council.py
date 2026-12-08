import json
import os
import re
import hashlib
from pathlib import Path
from typing import Dict, Any
from engine.auto_icon_forge import forge_app_icon
from engine.ai_router import QuantumAIRoot
from engine.cosmic_guru_2526 import upgrade_infinite_memory

ai_engine = QuantumAIRoot()


def _synthesize_dynamic_title(prompt: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9\s]", " ", prompt).strip()
    stop = {"build", "create", "make", "develop", "for", "with", "and", "the", "a", "an", "app", "application", "using", "in", "to", "of"}
    keywords = [w for w in clean.split() if w.lower() not in stop]
    return " ".join(keywords[:3]).title() if keywords else "AI Custom App"


def _synthesize_palette(prompt: str) -> str:
    palettes = ["#00E5FF", "#FF4081", "#00E676", "#FF6D00", "#7C4DFF", "#FFD740"]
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
        sys_p = """You are a Senior Android Architect designing a clean, modular Jetpack Compose application like Google AI Studio.
Analyze the user prompt and design 5 to 6 modular .kt files.
Return ONLY a valid JSON object with this exact structure:
{
  "app_name": "Short 2-3 word app title",
  "type": "APP",
  "files": [
    {"path": "Models.kt", "purpose": "All data classes, enums, and realistic sample items for the user prompt"},
    {"path": "OfflineStorage.kt", "purpose": "SharedPreferences JSON persistence manager so user data survives restarts"},
    {"path": "ThemeComponents.kt", "purpose": "Reusable Material3 cards, headers, stat badges, and glassmorphic containers"},
    {"path": "DashboardScreen.kt", "purpose": "Main interactive screen tailored to the user prompt with live state updates"},
    {"path": "DetailScreen.kt", "purpose": "Secondary screen for analytics, history, or adding new entries"},
    {"path": "MainActivity.kt", "purpose": "Entry point ComponentActivity hosting MaterialTheme, Scaffold, TopAppBar, and NavigationBar"}
  ]
}"""
        try:
            raw = ai_engine.generate(f"User App Idea: {user_prompt}", system_prompt=sys_p, temperature=0.25, json_mode=True)
            data = json.loads(raw)
            app_name = data.get("app_name") or _synthesize_dynamic_title(user_prompt)
            files = data.get("files", [])
            if not files or not any(f.get("path", "").endswith("MainActivity.kt") for f in files):
                raise ValueError("Invalid file list")
        except Exception as e:
            print(f"[Architect] Using structured multi-file blueprint ({e})")
            app_name = _synthesize_dynamic_title(user_prompt)
            files = [
                {"path": "Models.kt", "purpose": "Data models and realistic sample items"},
                {"path": "OfflineStorage.kt", "purpose": "Local SharedPreferences persistence"},
                {"path": "ThemeComponents.kt", "purpose": "Reusable Material3 UI components"},
                {"path": "DashboardScreen.kt", "purpose": "Main interactive screen"},
                {"path": "DetailScreen.kt", "purpose": "Secondary summary & analytics screen"},
                {"path": "MainActivity.kt", "purpose": "MainActivity with Scaffold & NavigationBar"},
            ]

        return {
            "type": "APP",
            "app_name": app_name,
            "primary_hex": _synthesize_palette(user_prompt),
            "prompt": user_prompt,
            "files": files,
        }

    def reset_app_skeleton(self):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.rglob("*.kt"):
            f.unlink()

    def generate_auto_icon_and_theme(self, plan: Dict[str, Any]):
        try:
            forge_app_icon(plan.get("app_name", "Custom App"), plan.get("primary_hex", "#00E5FF"))
        except Exception as e:
            print(f"[IconForge] Fallback icon used: {e}")

    def build_secure_manifest(self, plan: Dict[str, Any]):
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

        sys_prompt = f"""You are a Senior Android Jetpack Compose Developer (Google AI Studio Standard).
Generate a COMPLETE, 100% COMPILABLE multi-file Android app in package `{self.pkg_name}`.

You MUST generate ALL of these files in the SAME package `{self.pkg_name}`:
{file_list_str}

STRICT COMPILATION RULES (MUST OBEY):
1. Output ONLY a valid JSON object mapping each filename to its complete Kotlin source code:
   {{"Models.kt": "package {self.pkg_name}\\n...", "MainActivity.kt": "package {self.pkg_name}\\n..."}}
2. Every file MUST start with `package {self.pkg_name}` (flat package, no subpackages).
3. Use ONLY standard AndroidX Compose Material3 APIs (`androidx.compose.material3.*`, `androidx.compose.foundation.*`, `androidx.compose.runtime.*`, `androidx.compose.ui.*`).
4. Do NOT use external third-party libraries (NO Coil, NO Retrofit, NO Room, NO Navigation-Compose, NO Gson/Moshi—use `org.json.JSONArray` & `org.json.JSONObject` for storage).
5. Use ONLY safe standard icons from `Icons.Default` (`Home`, `Add`, `Delete`, `Check`, `Star`, `Search`, `Info`, `Settings`, `List`, `Edit`, `Refresh`, `Send`, `Favorite`, `PlayArrow`).
6. Annotate Composables using experimental Material3 APIs (like `TopAppBar`, `FilterChip`, `ExposedDropdownMenuBox`) with `@OptIn(ExperimentalMaterial3Api::class)`.
7. Ensure every function, data class, and composable referenced in `MainActivity.kt` is cleanly defined and matches exact parameter types."""

        user_msg = f"Generate the complete multi-file JSON codebase for App '{app_title}'.\nUser Prompt: {user_prompt}"

        try:
            print(f"[FactoryCouncil] Generating {len(file_specs)} modular Kotlin files...")
            raw_json = ai_engine.generate(user_msg, system_prompt=sys_prompt, temperature=0.25, json_mode=True)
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
                print(f"[FactoryCouncil] Successfully generated {len(cleaned_map)} modular Kotlin files!")
                return cleaned_map
        except Exception as e:
            print(f"[FactoryCouncil] Multi-file generation error: {e}")

        return _build_dynamic_fallback_files(self.pkg_name, app_title, user_prompt)


def _build_dynamic_fallback_files(pkg_name: str, app_title: str, user_prompt: str) -> Dict[str, str]:
    safe_title = app_title.replace('"', "'")
    safe_prompt = user_prompt.replace('"', "'")[:180]
    models_kt = f"""package {pkg_name}

data class StudioRecord(
    val id: Long,
    val title: String,
    val category: String,
    val amountOrValue: String,
    val completed: Boolean = false
)
"""
    storage_kt = f"""package {pkg_name}

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

class OfflineStorage(context: Context) {{
    private val prefs = context.getSharedPreferences("ai_studio_store", Context.MODE_PRIVATE)

    fun saveRecords(items: List<StudioRecord>) {{
        val arr = JSONArray()
        items.forEach {{ item ->
            val obj = JSONObject()
            obj.put("id", item.id)
            obj.put("title", item.title)
            obj.put("category", item.category)
            obj.put("val", item.amountOrValue)
