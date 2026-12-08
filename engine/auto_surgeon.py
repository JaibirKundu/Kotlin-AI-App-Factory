import ast
import re
from pathlib import Path


def heal_twin_engines():
    # Self-heal kalki_auto_healer.py if it ever gets a syntax or argument bug
    kalki = Path("engine/kalki_auto_healer.py")
    if kalki.exists():
        txt = kalki.read_text(encoding="utf-8", errors="ignore")
        fixed = txt.replace(", use_search=False", "")
        if fixed != txt:
            kalki.write_text(fixed, encoding="utf-8")
            print("[AutoSurgeon] Twin-Healed kalki_auto_healer.py!")
        try:
            ast.parse(kalki.read_text(encoding="utf-8", errors="ignore"))
        except SyntaxError:
            safe_kalki = (
                "from pathlib import Path\n"
                "from engine.auto_surgeon import run_surgeon\n"
                "def heal_build():\n"
                "    print('[Kalki-Phoenix] Rebuilt self & running deep surgery...')\n"
                "    run_surgeon()\n"
                "if __name__ == '__main__':\n"
                "    heal_build()\n"
            )
            kalki.write_text(safe_kalki, encoding="utf-8")
            print("[AutoSurgeon] Revived kalki_auto_healer.py from syntax crash!")


def heal_kotlin_files():
    java_dir = Path("app/src/main/java")
    if not java_dir.exists():
        return

    valid_icons = {
        "Home", "Add", "Delete", "Check", "Star", "Search", "Info", "Settings",
        "List", "Edit", "Refresh", "Send", "Favorite", "PlayArrow", "Close",
        "ArrowBack", "MoreVert", "Share", "Person", "DateRange", "Notifications",
        "Warning", "Done", "Clear", "Menu", "AccountCircle", "ShoppingCart",
        "Phone", "Email", "Lock", "CheckCircle", "AddCircle", "Build", "Face",
    }

    auto_imports = [
        (r"\.dp\b", "androidx.compose.ui.unit.dp"),
        (r"\.sp\b", "androidx.compose.ui.unit.sp"),
        (r"\.clickable\b", "androidx.compose.foundation.clickable"),
        (r"\bverticalScroll\b|\brememberScrollState\b|\bhorizontalScroll\b", "androidx.compose.foundation.*"),
        (r"\bremember\b|\bmutableStateOf\b|\bmutableIntStateOf\b|\bmutableFloatStateOf\b|\bmutableDoubleStateOf\b|\bmutableStateListOf\b|\bLaunchedEffect\b|\bderivedStateOf\b|\bDisposableEffect\b", "androidx.compose.runtime.*"),
        (r"\bModifier\b", "androidx.compose.ui.Modifier"),
        (r"\bAlignment\b", "androidx.compose.ui.Alignment"),
        (r"\bColor\b|\bBrush\b", "androidx.compose.ui.graphics.*"),
        (r"\bFontWeight\b|\bTextAlign\b", "androidx.compose.ui.text.font.FontWeight"),
        (r"\bTextAlign\b", "androidx.compose.ui.text.style.TextAlign"),
        (r"\bTextOverflow\b", "androidx.compose.ui.text.style.TextOverflow"),
        (r"\bRoundedCornerShape\b|\bCircleShape\b", "androidx.compose.foundation.shape.*"),
        (r"\bLazyColumn\b|\bLazyRow\b|\bitems\(", "androidx.compose.foundation.lazy.*"),
        (r"\bIcons\.", "androidx.compose.material.icons.Icons"),
        (r"\bIcons\.Default\.", "androidx.compose.material.icons.filled.*"),
        (r"\bLocalContext\b", "androidx.compose.ui.platform.LocalContext"),
        (r"\bCanvas\b", "androidx.compose.foundation.Canvas"),
        (r"\bOffset\b|\bSize\b", "androidx.compose.ui.geometry.*"),
        (r"\bStroke\b", "androidx.compose.ui.graphics.drawscope.Stroke"),
        (r"\bNavHost\b|\bcomposable\b|\brememberNavController\b", "androidx.navigation.compose.*"),
        (r"\bKeyboardOptions\b", "androidx.compose.foundation.text.KeyboardOptions"),
        (r"\bKeyboardType\b", "androidx.compose.ui.text.input.KeyboardType"),
        (r"\bTextToSpeech\b", "android.speech.tts.TextToSpeech"),
        (r"\bLocale\b", "java.util.Locale"),
    ]

    for kt in java_dir.rglob("*.kt"):
        txt = kt.read_text(encoding="utf-8", errors="ignore")
        txt = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", txt.strip(), flags=re.IGNORECASE).strip()

        txt = re.sub(r"\bBottomNavigationItem\b", "NavigationBarItem", txt)
        txt = re.sub(r"\bBottomNavigation\b", "NavigationBar", txt)
        txt = re.sub(r"\bDivider\(", "HorizontalDivider(", txt)
        txt = re.sub(r"\bTextFieldDefaults\.outlinedTextFieldColors\b", "OutlinedTextFieldDefaults.colors", txt)
        txt = re.sub(r"\bButtonDefaults\.buttonColors\(\s*backgroundColor\s*=", "ButtonDefaults.buttonColors(containerColor =", txt)
        txt = re.sub(r"\bTopAppBar\(\s*backgroundColor\s*=", "TopAppBar(colors = TopAppBarDefaults.topAppBarColors(containerColor =", txt)

        def _fix_icon(m):
            ic = m.group(1)
            return f"Icons.Default.{ic}" if ic in valid_icons else "Icons.Default.Star"

        txt = re.sub(r"Icons\.Default\.([A-Za-z0-9_]+)", _fix_icon, txt)

        lines = txt.splitlines()
        pkg_idx = next((i for i, l in enumerate(lines) if l.strip().startswith("package ")), 0)
        added = []
        for pattern, imp in auto_imports:
            base_check = imp.replace(".*", "")
            if re.search(pattern, txt) and base_check not in txt:
                added.append(f"import {imp}")
        if added:
            lines = lines[: pkg_idx + 1] + added + lines[pkg_idx + 1 :]
            print(f"[AutoSurgeon] Healed {len(added)} imports/APIs in {kt.name}")
        kt.write_text("\n".join(lines) + "\n", encoding="utf-8")


def heal_manifest():
    mf = Path("app/src/main/AndroidManifest.xml")
    lbl = "AI Studio App"
    if mf.exists():
        m = re.search(r'android:label="([^"]+)"', mf.read_text(errors="ignore"))
        if m:
            lbl = m.group(1)
    xml_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<manifest xmlns:android="http://android.com" xmlns:tools="http://android.com">',
        '    <uses-permission android:name="android.permission.INTERNET" />',
        '    <uses-permission android:name="android.permission.CAMERA" />',
        '    <uses-permission android:name="android.permission.RECORD_AUDIO" />',
        '    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />',
        '    <uses-permission android:name="android.permission.VIBRATE" />',
        '    <uses-feature android:name="android.hardware.camera" android:required="false" />',
        '    <application',
        '        tools:replace="android:allowBackup,android:label,android:theme,android:usesCleartextTraffic"',
        '        android:allowBackup="false"',
        '        android:usesCleartextTraffic="true"',
        '        android:icon="@mipmap/ic_launcher"',
        '        android:roundIcon="@mipmap/ic_launcher_round"',
        f'        android:label="{lbl}"',
        '        android:theme="@android:style/Theme.Material.NoActionBar">',
        '        <activity android:name=".MainActivity" android:exported="true">',
        '            <intent-filter>',
        '                <action android:name="android.intent.action.MAIN" />',
        '                <category android:name="android.intent.category.LAUNCHER" />',
        '            </intent-filter>',
        '        </activity>',
        '    </application>',
        '</manifest>',
    ]
    mf.parent.mkdir(parents=True, exist_ok=True)
    mf.write_text("\n".join(xml_lines) + "\n", encoding="utf-8")
    print("[AutoSurgeon] Manifest 100% healed & locked.")


def run_surgeon():
    heal_twin_engines()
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
