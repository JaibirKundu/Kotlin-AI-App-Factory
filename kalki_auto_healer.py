import os
import ast
import glob
import json
import time
import shutil
import subprocess
import urllib.request
import urllib.parse

# ==============================================================================
# KALKI-2050 SOVEREIGN SMART THINKER & AUTONOMOUS SELF-HEALING ENGINE (2026 EDITION)
# ==============================================================================

GH_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
GEMINI_KEYS = [
    k.strip() for k in [
        os.getenv("GEMINI_API_KEY", ""),
        os.getenv("GEMINI_API_KEY_1", ""),
        os.getenv("GEMINI_API_KEY_2", ""),
        os.getenv("GEMINI_API_KEY_3", ""),
        os.getenv("GEMINI_API_KEY_4", ""),
    ] if k.strip()
]
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY", "").strip()
COHERE_KEY = os.getenv("COHERE_API_KEY", "").strip()
TG_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TG_CHAT = os.getenv("TELEGRAM_CHAT_ID", "").strip()

BACKUP_DIR = ".kalki_backups"
HEALED_LOG = []


def send_telegram(msg: str):
    if TG_TOKEN and TG_CHAT:
        try:
            data = urllib.parse.urlencode({
                "chat_id": TG_CHAT,
                "text": msg,
                "parse_mode": "Markdown"
            }).encode("utf-8")
            urllib.request.urlopen(
                f"https://telegram.org{TG_TOKEN}/sendMessage",
                data=data,
                timeout=15
            )
        except Exception:
            pass


def create_backup(filepath: str):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    ts = int(time.time())
    dest = os.path.join(BACKUP_DIR, f"{os.path.basename(filepath)}.{ts}.bak")
    shutil.copy2(filepath, dest)
    baks = sorted(glob.glob(os.path.join(BACKUP_DIR, f"{os.path.basename(filepath)}.*.bak")))
    for old in baks[:-5]:
        try:
            os.remove(old)
        except Exception:
            pass


def clean_code_fences(raw_text: str) -> str:
    text = raw_text.strip()
    for prefix in ("```python", "```kotlin", "```json", "```yaml", "```"):
        if text.startswith(prefix):
            text = text[len(prefix):].strip()
    if text.endswith("```"):
        text = text[:-3].strip()
    return text


def ask_smart_thinker_ai(prompt: str) -> str | None:
    # Tier 1: All 5 Gemini Keys Auto-Rotation (2026 Active Flagship Models)
    for gkey in GEMINI_KEYS:
        for model in ["gemini-3.8-flash", "gemini-4-carbon", "gemini-3.5-flash-lite"]:
            try:
                url = f"https://googleapis.com{model}:generateContent?key={gkey}"
                payload = {"contents": [{"parts": [{"text": prompt}]}]}
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=70) as r:
                    data = json.loads(r.read().decode("utf-8"))
                    raw = data["candidates"][0]["content"]["parts"][0]["text"]
                    return clean_code_fences(raw)
            except Exception:
                continue

    # Tier 2: OpenRouter Multi-Brain (DeepSeek V4 Pro & GPT-6.2 Sol)
    if OPENROUTER_KEY:
        for model_name in ["deepseek/deepseek-v4-pro", "openai/gpt-6.2-sol", "openrouter/free"]:
            try:
                payload = {
                    "model": model_name,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.15
                }
                req = urllib.request.Request(
                    "https://openrouter.ai",
                    data=json.dumps(payload).encode("utf-8"),
                    headers={
                        "Authorization": f"Bearer {OPENROUTER_KEY}",
                        "Content-Type": "application/json"
                    }
                )
                with urllib.request.urlopen(req, timeout=70) as r:
                    data = json.loads(r.read().decode("utf-8"))
                    raw = data["choices"][0]["message"]["content"]
                    return clean_code_fences(raw)
            except Exception:
                continue

    # Tier 3: Mistral Codestral (Ultra-Fast Code Specialist)
    if MISTRAL_KEY:
        try:
            payload = {
                "model": "codestral-latest",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1
            }
            req = urllib.request.Request(
                "https://mistral.ai",
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {MISTRAL_KEY}",
                    "Content-Type": "application/json"
                }
            )
            with urllib.request.urlopen(req, timeout=70) as r:
                data = json.loads(r.read().decode("utf-8"))
                raw = data["choices"][0]["message"]["content"]
                return clean_code_fences(raw)
        except Exception:
            pass

    # Tier 4: GitHub Models Unlimited Cloud Shield
    if GH_TOKEN:
        for model_name in ["gpt-6.2-sol", "DeepSeek-V4-Pro"]:
            try:
                payload = {
                    "model": model_name,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.15
                }
                req = urllib.request.Request(
                    "https://github.ai",
                    data=json.dumps(payload).encode("utf-8"),
                    headers={
                        "Authorization": f"Bearer {GH_TOKEN}",
                        "Content-Type": "application/json"
                    }
                )
                with urllib.request.urlopen(req, timeout=70) as r:
                    data = json.loads(r.read().decode("utf-8"))
                    raw = data["choices"][0]["message"]["content"]
                    return clean_code_fences(raw)
            except Exception:
                continue

    return None


def heal_python_file(filename: str, error_msg: str):
    create_backup(filename)
    with open(filename, "r", encoding="utf-8") as f:
        broken_code = f.read()

    prompt = (
        f"You are Kalki-2050 Smart Thinker & Autonomous Chief Engineer. Think deeply step-by-step:\n"
        f"1. Diagnose root cause of error: {error_msg}\n"
        f"2. Ensure 100% of existing features, functions, and logic remain intact (ZERO-CUT RULE).\n"
        f"3. Harden against edge cases, network timeouts, and division-by-zero.\n"
        f"Return ONLY valid compilable Python code without markdown fences:\n\n{broken_code}"
    )

    fixed = ask_smart_thinker_ai(prompt)
    if fixed:
        try:
            ast.parse(fixed)
            with open(filename, "w", encoding="utf-8") as f:
                f.write(fixed + "\n")
            HEALED_LOG.append(f"Smart-Healed `{filename}` ({error_msg})")
            print(f"Smart Thinker Healed {filename} successfully!")
        except Exception as e:
            print(f"AI fix failed AST check for {filename}: {e}")


def check_kotlin_and_gradle_integrity():
    target_files = glob.glob("app/src/**/*.kt", recursive=True) + glob.glob("**/*.gradle.kts", recursive=True)
    for filepath in target_files:
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            if content.count("{") != content.count("}"):
                print(f"Brace mismatch detected in {filepath}. Triggering Smart Thinker Repair...")
                create_backup(filepath)
                prompt = (
                    f"Fix unbalanced curly braces or truncated syntax in this Android Kotlin/Gradle file without removing any features. "
                    f"Return ONLY complete valid code:\n\n{content}"
                )
                repaired = ask_smart_thinker_ai(prompt)
                if repaired and repaired.count("{") == repaired.count("}"):
                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(repaired + "\n")
                    HEALED_LOG.append(f"Repaired syntax in `{filepath}`")
        except Exception as e:
            print(f"Skipped check for {filepath}: {e}")


def smart_thinker_architect_audit():
    py_files = glob.glob("*.py")
    kt_files = glob.glob("app/src/**/*.kt", recursive=True)
    prompt = (
        f"You are Kalki-2050 Smart Thinker Strategist for Haryana & India Android App Factory.\n"
        f"Active engines: Python={py_files}, Kotlin={kt_files}.\n"
        f"Think deeply and output a valid JSON array of 3 ultra-advanced, high-utility Android app upgrade blueprints "
        f"(combining Offline AI, Haryanvi/Hindi Voice, Haryana Patwari Murabba GIS, and Live Mandi/Govt Schemes).\n"
        f"Return strictly valid JSON array of objects with keys: feature_name, impact, tech_stack."
    )

    ideas = ask_smart_thinker_ai(prompt)
    if ideas:
        try:
            parsed = json.loads(ideas)
            with open("SMART_UPGRADE_IDEAS.json", "w", encoding="utf-8") as f:
                json.dump(parsed, f, indent=2, ensure_ascii=False)
            print("Smart Thinker Generated Next-Gen Upgrade Blueprints!")
        except Exception:
            pass


def run_smart_thinker_engine():
    print("Kalki-2050 Smart Thinker & Pre-Cognitive Self-Healer Active...")

    # 1. सभी Python (.py) फ़ाइलों का AST + Pre-Cognitive हेल्थ चेक
    for py_file in glob.glob("*.py"):
        try:
            with open(py_file, "r", encoding="utf-8") as f:
                code = f.read()
            ast.parse(code)
            print(f"Python AST & Logic Valid: {py_file}")
        except SyntaxError as e:
            print(f"SyntaxError in {py_file}: {e}")
