import py_compile
import re
from pathlib import Path


def heal_kotlin_files():
    java_dir = Path("app/src/main/java")
    if not java_dir.exists():
        return
    auto_imports = [
        (r"\.dp\b", "androidx.compose.ui.unit.dp"),
        (r"\.sp\b", "androidx.compose.ui.unit.sp"),
        (r"\.clickable\b", "androidx.compose.foundation.clickable"),
        (r"\bremember\b|\bmutableStateOf\b|\bmutableIntStateOf\b|\bmutableFloatStateOf\b|\bmutableStateListOf\b|\bLaunchedEffect\b", "androidx.compose.runtime.*"),
        (r"\bModifier\b", "androidx.compose.ui.Modifier"),
        (r"\bAlignment\b", "androidx.compose.ui.Alignment"),
        (r"\bColor\b", "androidx.compose.ui.graphics.Color"),
        (r"\bFontWeight\b", "androidx.compose.ui.text.font.FontWeight"),
        (r"\bRoundedCornerShape\b|\bCircleShape\b", "androidx.compose.foundation.shape.*"),
        (r"\bLazyColumn\b|\bLazyRow\b|\bitems\(", "androidx.compose.foundation.lazy.*"),
        (r"\bIcons\.", "androidx.compose.material.icons.Icons"),
        (r"\bIcons\.Default\.", "androidx.compose.material.icons.filled.*"),
        (r"\bLocalContext\b", "androidx.compose.ui.platform.LocalContext"),
    ]
    for kt in java_dir.rglob("*.kt"):
        txt = kt.read_text(encoding="utf-8", errors="ignore")
        # Remove markdown fences if leaked
        txt = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", txt.strip(), flags=re.IGNORECASE).strip()
        lines = txt.splitlines()
        pkg_idx = next((i for i, l in enumerate(lines) if l.strip().startswith("package ")), 0)
        added = []
        for pattern, imp in auto_imports:
            base_check = imp.replace(".*", "")
            if re.search(pattern, txt) and base_check not in txt:
                added.append(f"import {imp}")
        if added:
            lines = lines[: pkg_idx + 1] + added + lines[pkg_idx + 1 :]
            print(f"[AutoSurgeon] Auto-healed {len(added)} imports in {kt.name}")
        kt.write_text("\n".join(lines) + "\n", encoding="utf-8")


def heal_manifest():
    mf = Path("app/src/main/AndroidManifest.xml")
    lbl = "AI Studio App"
    if mf.exists():
        m = re.search(r'android:label="([^"]+)"', mf.read_text(errors="ignore"))
        if m:
            lbl = m.group(1)
    clean_xml = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<manifest xmlns:android="http://android.com" xmlns:tools="http://android.com">\n'
        '    <uses-permission android:name="android.permission.INTERNET" />\n'
        '    <uses-permission android:name="android.permission.CAMERA" />\n'
        '    <uses-permission android:name="android.permission.RECORD_AUDIO" />\n'
        '    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />\n'
        '    <uses-feature android:name="android.hardware.camera" android:required="false" />\n'
        '    <application tools:replace="android:allowBackup,android:label,android:theme,android:usesCleartextTraffic" '
        'android:allowBackup="false" android:usesCleartextTraffic="true" android:icon="@mipmap/ic_launcher" '
        f'android:roundIcon="@mipmap/ic_launcher_round" android:label="{lbl}" '
        'android:theme="@android:style/Theme.Material.NoActionBar">\n'
        '        <activity android:name=".MainActivity" android:exported="true"><intent-filter>'
        '<action android:name="android.intent.action.MAIN" />'
        '<category android:name="android.intent.category.LAUNCHER" />'
        '</intent-filter></activity>\n'
        '    </application>\n'
        '</manifest>\n'
    )
    mf.parent.mkdir(parents=True, exist_ok=True)
    mf.write_text(clean_xml, encoding="utf-8")
    print("[AutoSurgeon] Manifest 100% healed & locked.")


def run_surgeon():
    for py in Path("engine").glob("*.py"):
        try:
            py_compile.compile(str(py), doraise=True)
        except Exception as e:
            print(f"[AutoSurgeon] Syntax warning in {py.name}: {e}")
    heal_kotlin_files()
    heal_manifest()
    g = Path("app/build.gradle.kts")
    if g.exists():
        s = g.read_text(encoding="utf-8", errors="ignore")
        s = re.sub(r'id\("org\.jetbrains\.kotlin\.android"\)\s*', "", s)
        s = re.sub(r"kotlinOptions\s*\{[^}]*\}", "", s)
        g.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    run_surgeon()
