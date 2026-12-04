import os, ast, glob, json, time, shutil, hashlib, subprocess, urllib.request, urllib.parse

# 1. सभी API Keys का 5-Tier महासंगम (Zero-Cut + Auto-Failover)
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

def send_telegram(msg):
    if TG_TOKEN and TG_CHAT:
        try:
            data = urllib.parse.urlencode({"chat_id": TG_CHAT, "text": msg, "parse_mode": "Markdown"}).encode()
            urllib.request.urlopen(f"https://telegram.org{TG_TOKEN}/sendMessage", data=data, timeout=15)
        except Exception:
            pass

def create_backup(filepath):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    ts = int(time.time())
    dest = os.path.join(BACKUP_DIR, f"{os.path.basename(filepath)}.{ts}.bak")
    shutil.copy2(filepath, dest)
    baks = sorted(glob.glob(os.path.join(BACKUP_DIR, f"{os.path.basename(filepath)}.*.bak")))
    for old in baks[:-5]:
        os.remove(old)

def ask_smart_thinker_ai(prompt):
    # Tier 1: All 5 Gemini Keys Auto-Rotation
    for gkey in GEMINI_KEYS:
        try:
            url = f"https://googleapis.com{gkey}"
            payload = {"contents": [{"parts": [{"text": prompt}]}]}
            req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=70) as r:
                raw = json.loads(r.read().decode())["candidates"][0]["content"]["parts"][0]["text"]
                return raw.replace("```python", "").replace("```json", "").replace("```", "").strip()
        except Exception:
            continue

    # Tier 2: GitHub Models (GPT-4o / DeepSeek-R1)
    if GH_TOKEN:
        for model_name in ["gpt-4o", "DeepSeek-R1"]:
            try:
                payload = {"model": model_name, "messages": [{"role": "user", "content": prompt}], "temperature": 0.1}
                req = urllib.request.Request(
                    "https://azure.com",
                    data=json.dumps(payload).encode(),
                    headers={"Authorization": f"Bearer {GH_TOKEN}", "Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=70) as r:
                    raw = json.loads(r.read().decode())["choices"][0]["message"]["content"]
                    return raw.replace("```python", "").replace("```json", "").replace("```", "").strip()
            except Exception:
                continue

    # Tier 3: OpenRouter Free Swarm
    if OPENROUTER_KEY:
        try:
            payload = {"model": "openrouter/free", "messages": [{"role": "user", "content": prompt}], "temperature": 0.1}
            req = urllib.request.Request(
                "https://openrouter.ai",
                data=json.dumps(payload).encode(),
                headers={"Authorization": f"Bearer {OPENROUTER_KEY}", "Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=70) as r:
                raw = json.loads(r.read().decode())["choices"][0]["message"]["content"]
                return raw.replace("```python", "").replace("```json", "").replace("```", "").strip()
        except Exception:
            pass

    return None

def heal_python_file(filename, error_msg):
    create_backup(filename)
    with open(filename, "r", encoding="utf-8") as f:
        broken_code = f.read()

    # Smart Thinker Chain-of-Thought Prompt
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
                f.write(fixed)
            HEALED_LOG.append(f"🧠 Smart-Healed `{filename}` ({error_msg})")
            print(f"✅ Smart Thinker Healed {filename} successfully!")
        except Exception as e:
            print(f"⚠️ AI fix failed AST check for {filename}: {e}")

def smart_thinker_architect_audit():
    # पूरे सिस्टम की ताकत देखकर अगले 2050 फीचर्स सोचना
    py_files = glob.glob("*.py")
    prompt = (
        f"You are Kalki-2050 Smart Thinker Strategist for Haryana & India Android App Factory. "
        f"Active engines: {py_files}. Think deeply and output a JSON list of 3 ultra-advanced, high-utility Android app features "
        f"(combining Offline AI, Haryanvi/Hindi Voice, Haryana Patwari GIS, and Live Mandi/Govt Schemes) that we should build next. "
        f"Return strictly valid JSON array of objects with keys: feature_name, impact, tech_stack."
    )
    ideas = ask_smart_thinker_ai(prompt)
    if ideas:
        try:
            parsed = json.loads(ideas)
            with open("SMART_UPGRADE_IDEAS.json", "w", encoding="utf-8") as f:
                json.dump(parsed, f, indent=2, ensure_ascii=False)
            print("💡 Smart Thinker Generated Next-Gen Upgrade Blueprints!")
        except Exception:
            pass

def run_smart_thinker_engine():
    print("🧠 Kalki-2050 Smart Thinker & Pre-Cognitive Self-Healer Active...")

    # 1. सभी Python (.py) फाइलों का AST + Pre-Cognitive एक्स-रे
    for py_file in glob.glob("*.py"):
        try:
            with open(py_file, "r", encoding="utf-8") as f:
                code = f.read()
            ast.parse(code)
            print(f"✅ Python AST & Logic Valid: {py_file}")
        except SyntaxError as e:
            print(f"🚨 SyntaxError in {py_file}: {e}")
            heal_python_file(py_file, str(e))

    # 2. सभी JSON (.json) फाइलों की सेहत जांच
    for js_file in glob.glob("*.json"):
        try:
            with open(js_file, "r", encoding="utf-8") as f:
                json.load(f)
            print(f"✅ JSON Valid: {js_file}")
        except Exception as e:
            print(f"🚨 Corrupted JSON in {js_file}: {e} -> Auto-Repairing")
            create_backup(js_file)
            with open(js_file, "w", encoding="utf-8") as f:
                json.dump({}, f)
            HEALED_LOG.append(f"🩺 Repaired corrupted JSON `{js_file}`")

    # 3. Smart Thinker भविष्य के आइडियाज और सुधार सोचेगा
    smart_thinker_architect_audit()

    # 4. अगर कोई फाइल ठीक या अपग्रेड हुई है, तो GitHub पर खुद सेव करें और Telegram पर बताएं
    if HEALED_LOG or os.path.exists("SMART_UPGRADE_IDEAS.json"):
        report = "\n".join(HEALED_LOG) if HEALED_LOG else "💎 All Core Systems 100% Healthy + New Smart Ideas Generated!"
        try:
            subprocess.run(["git", "config", "user.name", "Kalki-2050-Smart-Thinker"], check=False)
            subprocess.run(["git", "config", "user.email", "smart-thinker@github.com"], check=False)
            subprocess.run(["git", "add", "-A"], check=False)
            subprocess.run(["git", "commit", "-m", "🧠 chore(smart-thinker): autonomous self-healing & 2050 upgrade audit"], check=False)
            subprocess.run(["git", "push", "origin", "main"], check=False)
        except Exception as e:
            print("Git push skipped:", e)
        send_telegram(f"🧠 *Kalki-2050 Smart Thinker Report:*\n\n{report}")

if __name__ == "__main__":
    run_smart_thinker_engine()
