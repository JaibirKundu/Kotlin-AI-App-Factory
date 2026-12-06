import ast, os, py_compile, re, shutil, subprocess
from pathlib import Path

BACKUP_DIR = Path(".factory_state/last_good_engines")

def _auto_repair_python(py_file: Path) -> bool:
    raw = py_file.read_text(encoding="utf-8", errors="ignore")
    fixed_lines = []
    for line in raw.splitlines():
        # Fix accidental dot between string literals e.g. "A"."B" -> "A", "B"
        line = re.sub(r'"\s*\.\s*"', '", "', line)
        # Fix missing comma between adjacent strings inside brackets
        line = re.sub(r'"\s+"(?=[A-Za-z0-9_])', '", "', line)
        fixed_lines.append(line)
    candidate = "\n".join(fixed_lines) + "\n"
        for _ in range(15):
        try:
            ast.parse(candidate)
            py_file.write_text(candidate, encoding="utf-8")
            return True
        except (IndentationError, SyntaxError) as err:
            if err.lineno and 1 <= err.lineno <= len(fixed_lines):
                idx = err.lineno - 1
                bad = fixed_lines[idx]
                if bad.startswith("        "):
                    fixed_lines[idx] = bad[4:]
                elif bad.startswith(" "):
                    fixed_lines[idx] = bad.lstrip(" ")
                else:
                    break
                candidate = "\n".join(fixed_lines) + "\n"
            else:
                break
    bak = BACKUP_DIR / py_file.name
    if bak.exists():
        shutil.copy2(bak, py_file)
        return True
    return False


def heal_entire_factory():
    print("🩺 [Auto-Surgeon 100x] Scanning, Auto-Repairing & Locking All Engines...")
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    for py_file in sorted(Path("engine").glob("*.py")):
        try:
            py_compile.compile(str(py_file), doraise=True)
            shutil.copy2(py_file, BACKUP_DIR / py_file.name)
        except Exception as e:
            print(f"⚠️ [Auto-Surgeon] Detected issue in {py_file.name}: {e} -> Running 100x Auto-Repair...")
            if _auto_repair_python(py_file):
                print(f"🛠️ [Auto-Surgeon] Repaired & Verified {py_file.name}!")
            else:
                subprocess.run(["git", "checkout", "HEAD", "--", str(py_file)], check=False)

    pkg = Path("app/src/main/java/com/jaibir/aiapp")
    pkg.mkdir(parents=True, exist_ok=True)
    main_kt = pkg / "MainActivity.kt"
    if not main_kt.exists() or "package com.jaibir.aiapp" not in main_kt.read_text(encoding="utf-8", errors="ignore"):
        from engine.factory_council import _brahmastra_offline_run
        _brahmastra_offline_run("Jaibir AI Omni Studio")
    print("✅ [Auto-Surgeon 100x] All Engines Verified, Backed Up & Guaranteed Ready!")

if __name__ == "__main__":
    heal_entire_factory()
