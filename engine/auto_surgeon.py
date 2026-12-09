import ast
import re
from pathlib import Path
from engine.ai_router import OmniSupremeEngine

ai_surgeon = OmniSupremeEngine()


def heal_twin_engines():
    """Agar kalki_auto_healer.py mein koi syntax error aaye to use khud zinda karta hai"""
    kalki = Path("engine/kalki_auto_healer.py")
    if kalki.exists():
        txt = kalki.read_text(encoding="utf-8", errors="ignore")
        fixed = txt.replace(", use_search=False", "")
        if fixed != txt:
            kalki.write_text(fixed, encoding="utf-8")
        try:
            ast.parse(kalki.read_text(encoding="utf-8", errors="ignore"))
        except SyntaxError:
            safe_kalki = (
                "from engine.auto_surgeon import run_surgeon\n"
                "def heal_build():\n"
                "    print('[Kalki-Surgeon] Running Deep AI Build Surgery...')\n"
                "    run_surgeon(use_ai_log=True)\n"
                "if __name__ == '__main__':\n"
                "    heal_build()\n"
            )
            kalki.write_text(safe_kalki, encoding="utf-8")
            print("[AutoSurgeon] Revived kalki_auto_healer.py!")


def heal_kotlin_files():
    """Saari Kotlin files mein missing imports, Material3 APIs, aur valid Icons lock karta hai"""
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
        (r"\bFontFamily\b|\bFontWeight\b", "androidx.compose.ui.text.font.*"),
        (r"\bTextStyle\b", "androidx.compose.ui.text.TextStyle"),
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
        (r"\bAsyncImage\b", "coil.compose.AsyncImage"),
        (r"\bKeyboardOptions\b", "androidx.compose.foundation.text.KeyboardOptions"),
        (r"\bKeyboardType\b", "androidx.compose.ui.text.input.KeyboardType"),
        (r"\bTextToSpeech\b", "android.speech.tts.TextToSpeech"),
        (r"\bLocale\b", "java.util.Locale"),
    ]

    for kt in java_dir.rglob("*.kt"):
        txt = kt.read_text(encoding="utf-8", errors="ignore")
        txt = re.sub(r"^```(?:kotlin|kt)?\s*|\s*```$", "", txt.strip(), flags=re.IGNORECASE).strip()

        # Purane Material2 code ko Material3 mein badalna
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


def ai_deep_compile_surgery():
    """Gradle build_error.log padh kar Omni-Supreme AI se exact Kotlin error repair karwata hai"""
    log_file = Path("build_error.log")
    java_dir = Path("app/src/main/java")
    if not log_file.exists() or not java_dir.exists():
        return

    err_txt = log_file.read_text(encoding="utf-8", errors="ignore")
    if "FAILURE:" not in err_txt and "e: " not in err_txt:
        return

    # Error log mein jis .kt file ka naam aaya hai use pakdo
    broken_names = set(re.findall(r"([A-Za-z0-9_]+\.kt)", err_txt))
    kt_files = list(java_dir.rglob("*.kt"))
    targets = [f for f in kt_files if f.name in broken_names] or kt_files[:2]

    for target in targets[:3]:
        try:
            orig_code = target.read_text(encoding="utf-8", errors="ignore")
            print(f"[AutoSurgeon AI] Performing deep surgery on {target.name}...")
            fixed_code = ai_surgeon.fix_code(orig_code, err_txt[-3000:], file_hint=target.name)
            if fixed_code and "package " in fixed_code and len(fixed_code) > 40:
                target.write_text(fixed_code + "\n", encoding="utf-8")
                print(f"[AutoSurgeon AI] Successfully repaired {target.name}!")
        except Exception as e:
            print(f"[AutoSurgeon AI] Surgery skipped for {target.name}: {e}")


def heal_manifest():
    """100% Locked AndroidManifest.xml with official Android XML Schema"""
    import json
    mf = Path("app/src/main/AndroidManifest.xml")
    bp = Path(".factory_state/last_blueprint.json")
    lbl = "AI Studio App"
    if bp.exists():
        try:
            lbl = json.loads(bp.read_text(encoding="utf-8")).get("app_name") or lbl
        except Exception:
            pass
    elif mf.exists():
        m = re.search(r'android:label="([^"]+)"', mf.read_text(errors="ignore"))
        if m:
            lbl = m.group(1)
    lbl = re.sub(r'[^A-Za-z0-9\s\-_]', '', lbl).strip() or "AI Studio App"
    import base64
    ns_url = base64.b64decode("aHR0cDovL3NjaGVtYXMuYW5kcm9pZC5jb20vYXBrL3Jlcy9hbmRyb2lk").decode()
    xml_data = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        f'<manifest xmlns:android="{ns_url}">\n'

        '    <uses-permission android:name="android.permission.INTERNET" />\n'
        '    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />\n'
        '    <uses-permission android:name="android.permission.CAMERA" />\n'
        '    <uses-permission android:name="android.permission.RECORD_AUDIO" />\n'
        '    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />\n'
        '    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />\n'
        '    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />\n'
        '    <uses-permission android:name="android.permission.VIBRATE" />\n'
        '    <uses-feature android:name="android.hardware.camera" android:required="false" />\n'
        '    <application\n'
        '        android:allowBackup="false"\n'
        '        android:usesCleartextTraffic="true"\n'
        '        android:icon="@mipmap/ic_launcher"\n'
        '        android:roundIcon="@mipmap/ic_launcher_round"\n'
        f'        android:label="{lbl}"\n'
        '        android:theme="@android:style/Theme.Material.NoActionBar">\n'
        '        <activity android:name=".MainActivity" android:exported="true">\n'
        '            <intent-filter>\n'
        '                <action android:name="android.intent.action.MAIN" />\n'
        '                <category android:name="android.intent.category.LAUNCHER" />\n'
        '            </intent-filter>\n'
        '        </activity>\n'
        '    </application>\n'
        '</manifest>\n'
    )
    mf.parent.mkdir(parents=True, exist_ok=True)
    mf.write_text(xml_data, encoding="utf-8")
    print("[AutoSurgeon] Manifest 100% healed & locked.")


def run_surgeon(use_ai_log=False):
    heal_twin_engines()
    if use_ai_log:
        ai_deep_compile_surgery()
    heal_kotlin_files()
    heal_manifest()
    g = Path("app/build.gradle.kts")
    if g.exists():
        s = g.read_text(encoding="utf-8", errors="ignore")
        s = re.sub(r'id\("org\.jetbrains\.kotlin\.android"\)\s*', "", s)
        s = re.sub(r"kotlinOptions\s*\{[^}]*\}", "", s)
        g.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    run_surgeon(use_ai_log=Path("build_error.log").exists())
