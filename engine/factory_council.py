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
    words = [w for w in clean.split() if w.lower() not in stop]
    return " ".join(words[:3]).title() if words else "AI Custom App"


def _synthesize_palette(prompt: str) -> str:
    palettes = ["#00E5FF", "#FF4081", "#00E676", "#FF6D00", "#7C4DFF", "#FFD740"]
    return palettes[int(hashlib.sha256(prompt.encode()).hexdigest(), 16) % len(palettes)]


class FactoryCouncil:
    def __init__(self):
        self.app_dir = Path("app/src/main")
        self.pkg_name = "com.studio.quantum.factory"
        gradle = Path("app/build.gradle.kts")
        if gradle.exists():
            m = re.search(r'namespace\s*=\s*"([^"]+)"', gradle.read_text(errors="ignore"))
            if m:
                self.pkg_name = m.group(1)
        self.pkg_path = self.app_dir / "java" / Path(*self.pkg_name.split("."))

    def create_master_plan(self, user_prompt: str) -> Dict[str, Any]:
        sys_p = (
            "Design a modular Jetpack Compose Android app like Google AI Studio. "
            'Return ONLY JSON: {"app_name": "Title", "type": "APP", "files": ['
            '{"path": "Models.kt", "purpose": "Data models & sample data"},'
            '{"path": "OfflineStorage.kt", "purpose": "SharedPreferences storage"},'
            '{"path": "ThemeComponents.kt", "purpose": "Material3 reusable UI cards"},'
            '{"path": "DashboardScreen.kt", "purpose": "Main screen"},'
            '{"path": "DetailScreen.kt", "purpose": "Summary/Analytics screen"},'
            '{"path": "MainActivity.kt", "purpose": "ComponentActivity with Scaffold & NavigationBar"}]}'
        )
        try:
            data = json.loads(ai_engine.generate(f"App Idea: {user_prompt}", system_prompt=sys_p, temperature=0.2, json_mode=True))
            app_name = data.get("app_name") or _synthesize_dynamic_title(user_prompt)
            files = data.get("files", [])
            if not any(f.get("path", "").endswith("MainActivity.kt") for f in files):
                raise ValueError("Missing MainActivity")
        except Exception:
            app_name = _synthesize_dynamic_title(user_prompt)
            files = [
                {"path": "Models.kt", "purpose": "Models"},
                {"path": "OfflineStorage.kt", "purpose": "Storage"},
                {"path": "DashboardScreen.kt", "purpose": "Dashboard"},
                {"path": "MainActivity.kt", "purpose": "MainActivity"},
            ]
        return {"type": "APP", "app_name": app_name, "primary_hex": _synthesize_palette(user_prompt), "prompt": user_prompt, "files": files}

    def reset_app_skeleton(self):
        self.pkg_path.mkdir(parents=True, exist_ok=True)
        for f in self.pkg_path.rglob("*.kt"):
            f.unlink()

    def build_manifest_and_icon(self, plan: Dict[str, Any]):
        try:
            forge_app_icon(plan["app_name"], plan["primary_hex"])
        except Exception:
            pass
        self.app_dir.mkdir(parents=True, exist_ok=True)
        label = plan["app_name"].replace('"', "")
        xml = (
            '<?xml version="1.0" encoding="utf-8"?>\n<manifest xmlns:android="http://android.com">\n'
            '    <uses-permission android:name="android.permission.INTERNET" />\n'
            f'    <application android:allowBackup="false" android:icon="@mipmap/ic_launcher" android:roundIcon="@mipmap/ic_launcher_round" android:label="{label}" android:theme="@android:style/Theme.Material.NoActionBar">\n'
            '        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>\n'
            '    </application>\n</manifest>\n'
        )
        (self.app_dir / "AndroidManifest.xml").write_text(xml, encoding="utf-8")

    def generate_all_files(self, user_prompt: str, plan: Dict[str, Any]) -> Dict[str, str]:
        flist = "\n".join([f"- {f['path']}: {f.get('purpose', '')}" for f in plan["files"]])
        sys_p = (
            f"You are a Senior Android Jetpack Compose Developer. Generate a complete compilable multi-file app in package `{self.pkg_name}`.\n"
            f"Files to generate:\n{flist}\n"
            f"Rules: Output ONLY valid JSON mapping filename to Kotlin code. Every file starts with `package {self.pkg_name}`. "
            "Use ONLY standard AndroidX Compose Material3 and Icons.Default (Home, Add, Delete, Check, Star, Search, Info, Settings, List, Edit). "
            "No third-party libraries (use org.json for persistence). Add @OptIn(ExperimentalMaterial3Api::class) where needed."
        )
        try:
            raw = ai_engine.generate(f"Build App '{plan['app_name']}': {user_prompt}", system_prompt=sys_p, temperature=0.25, json_mode=True)
            fmap = json.loads(raw)
            out = {}
            for k, v in fmap.items():
                if k.endswith(".kt") and isinstance(v, str):
                    code = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", v.strip(), flags=re.IGNORECASE).strip()
                    if f"package {self.pkg_name}" not in code:
                        code = f"package {self.pkg_name}\n\n" + code
                    out[Path(k).name] = code
            if "MainActivity.kt" in out:
                print(f"[FactoryCouncil] Generated {len(out)} modular Kotlin files!")
                return out
        except Exception as e:
            print(f"[FactoryCouncil] AI error: {e}")
        return _minimal_fallback(self.pkg_name, plan["app_name"], user_prompt)


def _minimal_fallback(pkg: str, title: str, prompt: str) -> Dict[str, str]:
    t, p = title.replace('"', "'"), prompt.replace('"', "'")[:140]
    code = (
        f"package {pkg}\nimport android.os.Bundle\nimport androidx.activity.ComponentActivity\nimport androidx.activity.compose.setContent\n"
        "import androidx.compose.foundation.layout.*\nimport androidx.compose.material3.*\nimport androidx.compose.runtime.*\n"
        "import androidx.compose.ui.Modifier\nimport androidx.compose.ui.unit.dp\n"
        "class MainActivity : ComponentActivity() {\n"
        "    override fun onCreate(savedInstanceState: Bundle?) {\n"
        "        super.onCreate(savedInstanceState)\n"
        f'        setContent {{ MaterialTheme(colorScheme = darkColorScheme()) {{ Surface(Modifier.fillMaxSize()) {{ Column(Modifier.padding(20.dp)) {{ Text("{t}", style = MaterialTheme.typography.headlineMedium); Spacer(Modifier.height(12.dp)); Text("{p}") }} }} }} }}\n'
        "    }\n}\n"
    )
    return {"MainActivity.kt": code}


def brahmastra_offline_run(user_prompt: str = "Custom AI App"):
    c = FactoryCouncil()
    plan = {"type": "APP", "app_name": _synthesize_dynamic_title(user_prompt), "primary_hex": _synthesize_palette(user_prompt), "prompt": user_prompt}
    c.reset_app_skeleton()
    c.build_manifest_and_icon(plan)
    for k, v in _minimal_fallback(c.pkg_name, plan["app_name"], user_prompt).items():
        (c.pkg_path / k).write_text(v, encoding="utf-8")
    Path(".factory_state").mkdir(exist_ok=True)
    Path(".factory_state/last_blueprint.json").write_text(json.dumps(plan), encoding="utf-8")


_brahmastra_offline_run = brahmastra_offline_run


def run_factory(user_prompt: str):
    user_prompt = (user_prompt or "Smart AI Utility App").strip()
    c = FactoryCouncil()
    plan = c.create_master_plan(user_prompt)
    c.reset_app_skeleton()
    c.build_manifest_and_icon(plan)
    files = c.generate_all_files(user_prompt, plan)
    for k, v in files.items():
        (c.pkg_path / k).write_text(v, encoding="utf-8")
        print(f" -> Wrote {k} ({len(v)} chars)")
    plan["generated_files"] = list(files.keys())
    for d in [".factory_state", "factory_state"]:
        Path(d).mkdir(exist_ok=True)
        Path(f"{d}/last_blueprint.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
    upgrade_infinite_memory(f"Built {plan['app_name']}: {user_prompt}")


if __name__ == "__main__":
    run_factory(os.getenv("APP_IDEA", "Smart AI Utility App"))
