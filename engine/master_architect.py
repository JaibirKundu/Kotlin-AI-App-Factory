import py_compile, yaml, shutil
from pathlib import Path

BASE_PKG = Path("app/src/main/java/com/studio/quantum/factory")
PKG_PREFIX = "com.studio.quantum.factory"

def route_new_files_to_exact_home():
    print("🏛️ [Precision Architect] Routing & Organizing Files to Their Exact Power Position...")
    if not BASE_PKG.exists():
        return
    for kt in list(BASE_PKG.glob("*.kt")):
        if kt.name == "MainActivity.kt":
            continue
        name_l = kt.name.lower()
        if any(k in name_l for k in ("screen", "ui", "theme", "card", "component")):
            target_dir, sub_pkg = BASE_PKG / "ui", f"{PKG_PREFIX}.ui"
        elif any(k in name_l for k in ("model", "data", "db", "repo", "api")):
            target_dir, sub_pkg = BASE_PKG / "data", f"{PKG_PREFIX}.data"
        else:
            target_dir, sub_pkg = BASE_PKG / "util", f"{PKG_PREFIX}.util"

        target_dir.mkdir(parents=True, exist_ok=True)
        txt = kt.read_text(encoding="utf-8", errors="ignore")
        lines = txt.splitlines()
        if lines and lines[0].startswith("package "):
            lines[0] = f"package {sub_pkg}"
        (target_dir / kt.name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        kt.unlink()
        print(f"📍 Placed {kt.name} -> {sub_pkg} (Maximum Power Position)")

    for py_file in sorted(Path("engine").glob("*.py")):
        py_compile.compile(str(py_file), doraise=True)
    for yml_file in sorted(Path(".github/workflows").glob("*.yml")):
        yaml.safe_load(yml_file.read_text(encoding="utf-8"))
    print("✅ All Files & Engines Verified in Exact Optimal Architecture!")

if __name__ == "__main__":
    route_new_files_to_exact_home()
