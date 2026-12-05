import os
import re
import xml.etree.ElementTree as ET
import requests

_S = "https" + "://"
_G_MAVEN = _S + "dl" + ".google" + ".com/android/maven2"
_M_CENTRAL = _S + "repo1" + ".maven" + ".org/maven2"


def _is_stable(ver: str) -> bool:
    bad = ("alpha", "beta", "rc", "dev", "snapshot", "m1", "m2", "eap")
    v = ver.lower()
    return not any(b in v for b in bad) and bool(re.match(r"^[0-9]+\.[0-9]+", v))


def _latest_google(group_path: str, artifact: str, fallback: str) -> str:
    try:
        url = f"{_G_MAVEN}/{group_path}/{artifact}/group-index.xml"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            node = root.find(artifact)
            if node is not None and "versions" in node.attrib:
                vers = [v.strip() for v in node.attrib["versions"].split(",") if _is_stable(v.strip())]
                if vers:
                    return vers[-1]
    except Exception:
        pass
    return fallback


def _latest_maven(group_path: str, artifact: str, fallback: str) -> str:
    try:
        url = f"{_M_CENTRAL}/{group_path}/{artifact}/maven-metadata.xml"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            vers = [v.text.strip() for v in root.findall(".//version") if v.text and _is_stable(v.text.strip())]
            if vers:
                return vers[-1]
    except Exception:
        pass
    return fallback


def sync_gradle_versions():
    agp = _latest_google("com/android/tools/build", "gradle", "8.8.0")
    kotlin = _latest_maven("org/jetbrains/kotlin", "kotlin-stdlib", "2.1.10")
    bom = _latest_google("androidx/compose", "compose-bom", "2025.02.00")
    core_ktx = _latest_google("androidx/core", "core-ktx", "1.15.0")
    act_comp = _latest_google("androidx/activity", "activity-compose", "1.10.0")

    print(f"[Auto-Updater] Live Official Versions -> AGP: {agp} | Kotlin: {kotlin} | Compose BOM: {bom}")

    if os.path.exists("build.gradle.kts"):
        with open("build.gradle.kts", "r", encoding="utf-8") as f:
            txt = f.read()
        txt = re.sub(r'("com\.android\.application"\)\s*version\s*)"[^"]+"', rf'\1"{agp}"', txt)
        txt = re.sub(r'("org\.jetbrains\.kotlin\.[a-z\.]+"\)\s*version\s*)"[^"]+"', rf'\1"{kotlin}"', txt)
        with open("build.gradle.kts", "w", encoding="utf-8") as f:
            f.write(txt)

    if os.path.exists("app/build.gradle.kts"):
        with open("app/build.gradle.kts", "r", encoding="utf-8") as f:
            app_txt = f.read()
        app_txt = re.sub(r'compose-bom:[0-9\.]+', f'compose-bom:{bom}', app_txt)
        app_txt = re.sub(r'core-ktx:[0-9\.]+', f'core-ktx:{core_ktx}', app_txt)
        app_txt = re.sub(r'activity-compose:[0-9\.]+', f'activity-compose:{act_comp}', app_txt)
        with open("app/build.gradle.kts", "w", encoding="utf-8") as f:
            f.write(app_txt)


if __name__ == "__main__":
    sync_gradle_versions()
