import ast
import os
from engine.ai_router import QuantumAIRoot


def evolve_factory(goal: str):
    print(f"[Self-Evolver] Upgrading Entire Factory for: {goal}")
    root = QuantumAIRoot()
    targets = [
        "engine/ai_router.py",
        "engine/factory_council.py",
        "engine/kalki_auto_healer.py",
        "engine/auto_updater.py",
    ]
    summary = {}
    for path in targets:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                summary[path] = f.read()[-2500:]

    sys_p = (
        "You are the Supreme Self-Evolving Architect of Kotlin-AI-App-Factory. "
        "Upgrade features, speed, accuracy, and 2026+ tech safely WITHOUT breaking existing classes or functions. "
        "Return ONLY valid JSON: {\"upgrades\": [{\"path\": \"engine/...\", \"append_code\": \"...\"}], \"note\": \"...\"}"
    )
    prompt = f"USER UPGRADE COMMAND: {goal}\nCURRENT ENGINE TAIL SNAPSHOT:\n{summary}\nGenerate safe additive Python upgrades."
    raw = root.generate_supreme(prompt, system_prompt=sys_p, json_mode=True, use_web=True)

    import json
    try:
        data = json.loads(raw)
    except Exception:
        print("[Self-Evolver] Response was not clean JSON, skipping unsafe write.")
        return

    for item in data.get("upgrades", []):
        path = item.get("path", "")
        code = item.get("append_code", "").strip()
        if path in targets and code and "os.system" not in code:
            with open(path, "r", encoding="utf-8") as f:
                orig = f.read()
            combined = orig + "\n\n# === AUTO-EVOLVED UPGRADE ===\n" + code + "\n"
            try:
                ast.parse(combined)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(combined)
                print(f"[Self-Evolver] Successfully Upgraded -> {path}")
            except SyntaxError as e:
                print(f"[Self-Evolver] Shield blocked syntax error in {path}: {e}")

    root.remember("last_factory_evolution", f"{goal} -> {data.get('note', 'Upgraded')}")


if __name__ == "__main__":
    cmd = os.getenv("EVOLVE_GOAL", "Upgrade entire factory speed, accuracy, and latest Android/AI tech")
    evolve_factory(cmd)
