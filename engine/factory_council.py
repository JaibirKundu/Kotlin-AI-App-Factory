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
        sys_p = (
            "You are an Android App Architect. Analyze the user prompt and return ONLY a JSON object with keys: "
            "'app_name' (short catchy 2-3 word title), 'type' ('APP' or 'GAME')."
        )
        try:
            raw = ai_engine.generate(f"User App Idea: {user_prompt}", system_prompt=sys_p, temperature=0.2, json_mode=True, mode="fast")
            data = json.loads(raw)
            app_name = data.get("app_name") or _synthesize_dynamic_title(user_prompt)
            ptype = data.get("type", "APP")
        except Exception:
            app_name = _synthesize_dynamic_title(user_prompt)
            ptype = "APP"

        return {
            "type": ptype,
            "app_name": app_name,
            "primary_hex": _synthesize_palette(user_prompt),
            "files": [{"path": "MainActivity.kt"}],
        }

    def _reset_app_skeleton(self):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.glob("*.kt"):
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

    def generate_file_lines(self, user_prompt: str, plan: Dict[str, Any]) -> str:
        app_title = plan.get("app_name", "AI App")
        sys_prompt = f"""You are a Senior Android Jetpack Compose Developer.
Write a COMPLETE, 100% COMPILABLE single-file Android app in `MainActivity.kt` for package `{self.pkg_name}`.

STRICT RULES TO PREVENT BUILD ERRORS:
1. Output ONLY raw Kotlin code. NO markdown backticks (```kotlin), NO explanations.
2. Must start with `package {self.pkg_name}` and include `class MainActivity : ComponentActivity()`.
3. Build the EXACT app requested by the user: "{user_prompt}" with title "{app_title}".
4. Use ONLY standard AndroidX Compose Material3 APIs (`androidx.compose.material3.*`, `androidx.compose.foundation.*`, `androidx.compose.runtime.*`, `androidx.compose.material.icons.Icons`, `androidx.compose.material.icons.filled.*`).
5. Do NOT use external third-party libraries (no Coil, no Retrofit, no Room, no Hilt, no Navigation-Compose) because only core Compose Material3 is in build.gradle.
6. Ensure all icons used exist in `Icons.Default` (e.g. Home, Add, Delete, Check, Refresh, PlayArrow, Star, Settings, Search, Info, Send, Edit, Close).
7. Make the UI rich, colorful, interactive, and fully functional with working buttons, state, and logic!
"""
        user_msg = f"Create the complete working Android Jetpack Compose app in MainActivity.kt for: {user_prompt}"

        try:
            print(f"[FactoryCouncil] Asking AI Swarm to code '{app_title}'...")
            raw_code = ai_engine.generate(user_msg, system_prompt=sys_prompt, temperature=0.25, json_mode=False, mode="swarm")
            clean_code = re.sub(r"^```(?:kotlin|kt)?\s*", "", raw_code.strip(), flags=re.IGNORECASE)
            clean_code = re.sub(r"\s*```$", "", clean_code).strip()

            if f"package {self.pkg_name}" not in clean_code:
                clean_code = f"package {self.pkg_name}\n\n" + clean_code

            if "class MainActivity" in clean_code and "setContent" in clean_code:
                print("[FactoryCouncil] AI generated custom app code successfully!")
                return clean_code
        except Exception as e:
            print(f"[FactoryCouncil] AI Generation error: {e}")

        return _fallback_custom_app(self.pkg_name, user_prompt, app_title)


def run_factory(user_prompt: str):
    if not user_prompt or not user_prompt.strip():
        user_prompt = "Smart AI Utility App"
    print(f"[Factory] Starting fresh build for prompt: {user_prompt}")
    council = FactoryCouncil()
    plan = council.create_master_plan(user_prompt)
    council._reset_app_skeleton()
    council._generate_auto_icon_and_theme(plan)
    council._build_secure_manifest(plan)

    code = council.generate_file_lines(user_prompt, plan)
    out_file = council.pkg_path / "MainActivity.kt"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(code, encoding="utf-8")

    os.makedirs(".factory_state", exist_ok=True)
    with open(".factory_state/last_blueprint.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2)
    try:
        upgrade_infinite_memory(f"Built {plan.get('type')}: {plan.get('app_name')}")
    except Exception:
        pass
    print(f"[Factory Trunk] BUILD READY: {plan.get('app_name')}")


def brahmastra_offline_run(user_prompt: str):
    run_factory(user_prompt)


def _fallback_custom_app(pkg_name: str, user_prompt: str, app_title: str) -> str:
    safe_title = app_title.replace('"', '\\"')
    safe_prompt = user_prompt.replace('"', '\\"').replace("\n", " ")
    return f"""package {pkg_name}

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

class MainActivity : ComponentActivity() {{
    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        setContent {{
            MaterialTheme(colorScheme = darkColorScheme()) {{
                Surface(modifier = Modifier.fillMaxSize()) {{
                    Column(
                        modifier = Modifier.fillMaxSize().padding(24.dp),
                        verticalArrangement = Arrangement.Center,
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {{
                        Text("{safe_title}", fontSize = 26.sp, fontWeight = FontWeight.Bold)
                        Spacer(modifier = Modifier.height(12.dp))
                        Text("Prompt: {safe_prompt}", fontSize = 15.sp)
                    }}
                }}
            }}
        }}
    }}
}}
"""


if __name__ == "__main__":
    prompt = os.getenv("APP_IDEA", "").strip()
    run_factory(prompt)
