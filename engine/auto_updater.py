import os
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
import requests

_S = "https" + "://"
_G_MAVEN = _S + "dl" + ".google" + ".com/android/maven2"
_M_CENTRAL = _S + "repo1" + ".maven" + ".org/maven2"
_FAST_HTTP = requests.Session()


def _is_stable(ver: str) -> bool:
    bad = ("alpha", "beta", "rc", "dev", "snapshot", "m1", "m2", "eap", "preview")
    v = ver.lower()
    return not any(b in v for b in bad) and bool(re.match(r"^[0-9]+\.[0-9]+", v))


def _ver_tuple(ver: str):
    return tuple(int(x) for x in re.findall(r"\d+", ver))


def _is_newer(candidate: str, current: str) -> bool:
    if not candidate:
        return False
    if not current:
        return True
    return _ver_tuple(candidate) > _ver_tuple(current)


def _fetch_google(group_path: str, artifact: str) -> str:
    try:
        url = f"{_G_MAVEN}/{group_path}/group-index.xml"
        r = _FAST_HTTP.get(url, timeout=8)
        if r.status_code == 200:
            node = ET.fromstring(r.text).find(artifact)
            if node is not None and "versions" in node.attrib:
                vers = [v.strip() for v in node.attrib["versions"].split(",") if _is_stable(v.strip())]
                if vers:
                    return sorted(vers, key=_ver_tuple)[-1]
    except Exception:
        pass
    return ""


def _fetch_maven(group_path: str, artifact: str) -> str:
    try:
        url = f"{_M_CENTRAL}/{group_path}/{artifact}/maven-metadata.xml"
        r = _FAST_HTTP.get(url, timeout=8)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            vers = [v.text.strip() for v in root.findall(".//version") if v.text and _is_stable(v.text.strip())]
            if vers:
                return sorted(vers, key=_ver_tuple)[-1]
    except Exception:
        pass
    return ""


def _upgrade_ver_in_text(text: str, pattern: str, new_ver: str, fmt: str) -> str:
    if not new_ver:
        return text
    m = re.search(pattern, text)
    if m and _is_newer(new_ver, m.group(1)):
        return re.sub(pattern, fmt.format(new_ver), text, count=1)
    return text


def sync_gradle_versions():
    tasks = {
        "agp": (_fetch_google, "com/android/tools/build", "gradle"),
        "kotlin": (_fetch_maven, "org/jetbrains/kotlin", "kotlin-stdlib"),
        "bom": (_fetch_google, "androidx/compose", "compose-bom"),
        "core": (_fetch_google, "androidx/core", "core-ktx"),
        "act": (_fetch_google, "androidx/activity", "activity-compose"),
    }
    live = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = {k: ex.submit(fn, gp, art) for k, (fn, gp, art) in tasks.items()}
        for k, f in futs.items():
            live[k] = f.result()

    print(f"[Quantum Auto-Updater] Live Scan -> {live}")

    if os.path.exists("build.gradle.kts"):
        with open("build.gradle.kts", "r", encoding="utf-8") as f:
            txt = f.read()
        if live["agp"]:
            txt = re.sub(r'("com\.android\.application"\)\s*version\s*)"[^"]+"', rf'\1"{live["agp"]}"', txt)
        if live["kotlin"]:
            txt = re.sub(r'("org\.jetbrains\.kotlin\.[a-z\.]+"\)\s*version\s*)"[^"]+"', rf'\1"{live["kotlin"]}"', txt)
        with open("build.gradle.kts", "w", encoding="utf-8") as f:
            f.write(txt)

    if os.path.exists("app/build.gradle.kts"):
        with open("app/build.gradle.kts", "r", encoding="utf-8") as f:
            app_txt = f.read()
        app_txt = _upgrade_ver_in_text(app_txt, r"compose-bom:([0-9\.]+)", live["bom"], "compose-bom:{}")
        app_txt = _upgrade_ver_in_text(app_txt, r"core-ktx:([0-9\.]+)", live["core"], "core-ktx:{}")
        app_txt = _upgrade_ver_in_text(app_txt, r"activity-compose:([0-9\.]+)", live["act"], "activity-compose:{}")
        env_sdk = os.getenv("ANDROID_COMPILE_SDK", "")
        if env_sdk.isdigit() and int(env_sdk) > 37:
            app_txt = app_txt.replace("coerceAtLeast(37)", f"coerceAtLeast({env_sdk})")
        with open("app/build.gradle.kts", "w", encoding="utf-8") as f:
            f.write(app_txt)


if __name__ == "__main__":
    sync_gradle_versions()
