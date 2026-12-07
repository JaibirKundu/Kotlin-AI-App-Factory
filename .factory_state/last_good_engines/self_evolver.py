import ast, json, os, shutil
from pathlib import Path
from engine.ai_router import QuantumAIRoot


def evolve_factory(goal: str):
    print(f"🧬 [Self-Evolver 100x] Upgrading Factory with Exact Placement: {goal}")
    root = QuantumAIRoot()
    targets = [
        str(p) for p in Path(".").rglob("*")
        if p.is_file() and not any(part.startswith(".") and part != ".github" for part in p.parts)
        and p.suffix in {".py", ".kt", ".kts", ".xml", ".html", ".yml", ".json", ".md"}
    ]

    summary = {}
    for path in targets:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            summary[path] = content[:3000] + "\n...\n" + content[-3000:]

    sys_p = (
        "You are the 100x Supreme Self-Evolving Architect of Kotlin-AI-App-Factory. "
        "Maintain strict separation between Python orchestration (engine/*.py) and Android Kotlin/Gradle files. "
        "Never hardcode personal names or locations. "
        "Return ONLY valid JSON: {\"upgrades\": [{\"path\": \"engine/...\", \"mode\": \"REPLACE|INSERT_BEFORE|APPEND\", \"anchor\": \"target_snippet\", \"code\": \"...\"}], \"note\": \"...\"}"
    )
    prompt = f"USER UPGRADE COMMAND: {goal}\nENGINE SNAPSHOTS:\n{json.dumps(summary)[:16000]}"
    raw = root.generate_supreme(prompt, system_prompt=sys_p, json_mode=True)

    try:
        data = json.loads(raw)
    except Exception:
        print("⚠️ [Self-Evolver] Response was not clean JSON, skipping unsafe write.")
        return

    Path(".factory_state/upgrade_backups").mkdir(parents=True, exist_ok=True)
    is_explicit_upgrade = "[UPGRADE]" in goal.upper()

    for item in (data if isinstance(data, list) else data.get("upgrades", [])):
        path = item.get("path", "")
        mode = item.get("mode", "APPEND").upper()
        anchor = item.get("anchor", "").strip()
        code = item.get("code", "").strip()
        if not path or os.path.isdir(path) or not code or "os.system" in code: continue
        continue

        if os.path.isfile(path):
            shutil.copy2(path, f".factory_state/upgrade_backups/{Path(path).name}.bak")
            with open(path, "r", encoding="utf-8") as f:
                orig = f.read()
        else:
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            orig = ""

        if mode == "FULL_WRITE" and len(code) > 80:
            updated = code
        elif mode == "DELETE" and anchor and anchor in orig:
            updated = orig.replace(anchor, "")
        elif mode == "REPLACE" and anchor and anchor in orig:
            updated = orig.replace(anchor, code, 1)
        elif mode == "INSERT_BEFORE" and anchor and anchor in orig:
            if code in orig:
                continue
            updated = orig.replace(anchor, f"{code}\n{anchor}", 1)
        else:
            if code in orig:
                continue
            updated = (orig + f"\n\n# === AUTO-EVOLVED 100x UPGRADE ===\n{code}\n")

        if not is_explicit_upgrade and len(updated) < len(orig):
            print(f"🛡️ [Self-Evolver Guard] Blocked shrinking in {path} during normal mode")
            continue

        try:
            if path.endswith(".py"):
                ast.parse(updated)
            with open(path, "w", encoding="utf-8") as f:
                f.write(updated)
            diff_lines = len(updated.splitlines()) - len(orig.splitlines())
            with open("UPGRADE_HISTORY.md", "a", encoding="utf-8") as hf:
                hf.write(f"- **{path}** ({mode}, {diff_lines:+d} lines) -> Goal: {goal}\n")
            print(f"✅ [Self-Evolver 100x] Upgraded {path} ({mode}, {diff_lines:+d} lines)")
        except SyntaxError as e:
            print(f"❌ [Self-Evolver] Shield blocked syntax error in {path}: {e}")

    root.remember("last_factory_evolution", f"{goal} -> {data.get('note', '100x upgrade applied') if isinstance(data, dict) else '100x upgrade applied'}")


if __name__ == "__main__":
    cmd = os.getenv("EVOLVE_GOAL", "Upgrade entire factory speed, accuracy & self-healing")
    evolve_factory(cmd)
