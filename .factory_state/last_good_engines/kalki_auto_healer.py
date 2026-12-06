import os
import json
import sys
from pathlib import Path
from engine.ai_router import QuantumAIRoot

class KalkiAutoHealer:
    """
    2126 AUTONOMOUS BUILD DOCTOR & SELF-HEALING ENGINE (Z-SECURITY LOCKED)
    Diagnoses Gradle/Kotlin errors via Quantum Swarm, heals broken files,
    and saves permanent lessons into Brain Memory.
    """
    def __init__(self):
        self.root = QuantumAIRoot()
        self.pkg_path = Path("app/src/main/java/com/jaibir/aiapp")


    def _collect_kotlin_files(self):
        files_map = {}
        if self.pkg_path.exists():
            for kt_file in self.pkg_path.rglob("*.kt"):
                rel = str(kt_file.relative_to(self.pkg_path)).replace("\\", "/")
                files_map[rel] = kt_file.read_text(encoding="utf-8")
        return files_map

    def _extract_error_summary(self, log_text):
        lines = log_text.splitlines()
        err_lines = [ln for ln in lines if any(k in ln for k in ("e: ", "error:", "Unresolved reference", "FAILURE:", "Execution failed", "Exception"))]
        if err_lines:
            return "\n".join(err_lines[-35:])
        return "\n".join(lines[-45:])

    def heal_from_log(self, log_path="build_error.log"):
        import os

        if not os.path.exists(log_path):
            print("[Auto-Healer] No build_error.log found. System healthy!")
            return False

        raw_log = Path(log_path).read_text(encoding="utf-8", errors="ignore")
        error_focus = self._extract_error_summary(raw_log)
        current_files = self._collect_kotlin_files()

        if not current_files:
            print("[Auto-Healer] No Kotlin files found to heal.")
            return False

        sys_prompt = (
            "You are the 2126 Supreme Android Kotlin & Gradle Build Doctor. "
            "Analyze the Gradle compilation error and the current Kotlin source files. "
            "Fix ALL compilation errors cleanly using standard Jetpack Compose & Material 3 APIs. "
            "Return STRICT JSON mapping relative file paths to their COMPLETE fixed Kotlin code:\n"
            '{"lesson_learned": "1-line rule to avoid this error forever", "fixed_files": {"MainActivity.kt": "full fixed code..."}}'
        )

        files_blob = ""
        for fname, content in current_files.items():
            files_blob += f"\n--- FILE: {fname} ---\n{content}\n"

        user_prompt = f"""
        GRADLE BUILD ERROR LOG:
        {error_focus}

        CURRENT KOTLIN SOURCE FILES:
        {files_blob}

        Fix the broken file(s) completely and return valid JSON only.
        """

        print("[Auto-Healer] Diagnosing build failure via Quantum Swarm...")
        response = self.root.generate_supreme(user_prompt, sys_prompt, temperature=0.1, json_mode=True, mode="swarm", use_web=False)

        data = json.loads(response)
        fixed_files = data.get("fixed_files", {})
        lesson = data.get("lesson_learned", "Fixed Kotlin compilation error.")
        for old_kt in self.pkg_path.rglob("*.kt"):
            if old_kt.name != "MainActivity.kt":
                old_kt.unlink(missing_ok=True)

        healed_count = 0
        for rel_path, fixed_code in fixed_files.items():
            clean_rel = rel_path.lstrip("/")
            if clean_rel.endswith(".kt"):
                cleaned_lines = [ln for ln in fixed_code.strip().splitlines() if not ln.strip().startswith("```")]
                final_code = "\n".join(cleaned_lines).strip() + "\n"
                target = self.pkg_path / clean_rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(final_code, encoding="utf-8")
                healed_count += 1
                print(f"[Auto-Healer] Healed file -> {clean_rel}")

        if healed_count > 0:
            self.root.remember("build_fix", lesson)
            print(f"[Auto-Healer] Saved permanent wisdom to Brain Memory.")
            return True
        from engine.factory_council import _brahmastra_offline_run
        import os
        print("[Auto-Healer] Activating Instant Brahmastra Clean APK Fallback!")
        _brahmastra_offline_run(os.getenv("APP_IDEA", "Quantum Smart App"))
        return True



if __name__ == "__main__":
    target_log = os.getenv("BUILD_LOG_PATH", "build_error.log")
    healer = KalkiAutoHealer()
    success = healer.heal_from_log(target_log)
    sys.exit(0 if success else 1)
# === AUTO-HEALER (kalki_auto_healer.py) Z-SECURITY LOCKED 100% ===
