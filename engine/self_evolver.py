import ast, json, os, shutil
from pathlib import Path
from engine.ai_router import QuantumAIRoot

def evolve_factory(goal: str):
    print(f"🧬 [Self-Evolver 100x] Upgrading Factory with Exact Placement: {goal}")
    root = QuantumAIRoot()
    targets = [
        "engine/ai_router.py",
        "engine/factory_council.py",
        "engine/kalki_auto_healer.py",
        "engine/auto_surgeon.py",
        "engine/master_architect.py",
        "engine/singularity_command.py",
        "engine/cosmic_guru_2526.py",
        "engine/self_evolver.py",
        "app/build.gradle.kts",
        "docs/index.html",
    ]
    summary = {}
    for path in targets:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                summary[path] = content[:1500] + "\n...\n" + content[-2500:]

    sys_p = (
        "You are the 100x Supreme Self-Evolving Architect of Kotlin-AI-App-Factory. "
        "Place upgrades into their EXACT rightful file and position without breaking existing working code. "
        "Return ONLY valid JSON: {\"upgrades\": [{\"path\": \"engine/...\", \"mode\": \"INSERT_BEFORE|APPEND\", \"anchor\": \"exact anchor line or empty\", \"code\": \"...\"}], \"note\": \"...\"}"
    )
    prompt = f"USER UPGRADE COMMAND: {goal}\nENGINE SNAPSHOTS:\n{json.dumps(summary)[:12000]}"
    raw = root.generate_supreme(prompt, system_prompt=sys_p, json_mode=True)

    try:
        data = json.loads(raw)
    except Exception:
        print("⚠️ [Self-Evolver] Response was not clean JSON, skipping unsafe write.")
        return

    Path(".factory_state/upgrade_backups").mkdir(parents=True, exist_ok=True)
    for item in data.get("upgrades", []):
        path = item.get("path", "")
        mode = item.get("mode", "APPEND")
        anchor = item.get("anchor", "").strip()
        code = item.get("code", "").strip()
        if path in targets and code and "os.system" not in code and os.path.exists(path):
            shutil.copy2(path, f".factory_state/upgrade_backups/{Path(path).name}.bak")
            with open(path, "r", encoding="utf-8") as f:
                orig = f.read()
            if code in orig:
                continue
            if mode == "INSERT_BEFORE" and anchor and anchor in orig:
                updated = orig.replace(anchor, f"{code}\n{anchor}", 1)
            else:
                updated = orig + f"\n\n# === AUTO-EVOLVED 100x UPGRADE ===\n{code}\n"
            try:
                if path.endswith(".py"):
                    ast.parse(updated)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(updated)
                print(f"✅ [Self-Evolver 100x] Placed Upgrade in Exact Spot -> {path}")
            except SyntaxError as e:
                print(f"🛡️ [Self-Evolver 100x] Shield blocked syntax error in {path}: {e}")

    root.remember("last_factory_evolution", f"{goal} -> {data.get('note', '100x Upgrade Applied')}")

if __name__ == "__main__":
    cmd = os.getenv("EVOLVE_GOAL", "Upgrade entire factory speed, accuracy & self-healing")
    evolve_factory(cmd)
