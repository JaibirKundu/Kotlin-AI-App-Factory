import ast, json, os, shutil
from pathlib import Path
from engine.ai_router import QuantumAIRoot

def evolve_factory(goal: str):
    print(f"🧬 [Self-Evolver 100x] Upgrading Factory with Exact Placement: {goal}")
    root = QuantumAIRoot()
    targets = [
        str(p) for p in Path(", ").rglob("*")
        if p.is_file() and not any(part.startswith(", ") and part != ".github" for part in p.parts)
        and p.suffix in {".py", ".kt", ".kts", ".xml", ".html", ".yml", ".json", ".md"}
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
    for item in (data if isinstance(data, list) else data.get("upgrades", [])):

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
            if len(updated) <= len(orig):
                print(f"🛡️ [Self-Evolver Guard] Blocked shrinking/cutting in {path}!")
                continue
            try:
                if path.endswith(".py"):
                    ast.parse(updated)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(updated)
                added_lines = len(updated.splitlines()) - len(orig.splitlines())
                report = f"- **{path}**: +{added_lines} new lines added (0 lines deleted) | Goal: {goal}\n"
                with open("UPGRADE_HISTORY.md", "a", encoding="utf-8") as hf:
                    hf.write(report)
                print(f"✅ [Self-Evolver 100x] Upgraded {path} (+{added_lines} lines, 0 cut) -> Logged in UPGRADE_HISTORY.md")
            except SyntaxError as e:
                print(f"🛡️ [Self-Evolver 100x] Shield blocked syntax error in {path}: {e}")


    root.remember("last_factory_evolution", f"{goal} -> {data.get('note', '100x Upgrade Applied')}")

if __name__ == "__main__":
    cmd = os.getenv("EVOLVE_GOAL", "Upgrade entire factory speed, accuracy & self-healing")
    evolve_factory(cmd)
