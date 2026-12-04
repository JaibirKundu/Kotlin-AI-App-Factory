import os, json, re, time, hashlib, zipfile, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

# 1. सभी API Keys का महासंगम (आपकी मूल Keys + सभी 5 Gemini + OpenRouter + Mistral + Cohere)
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
GEMINI_KEY = GEMINI_KEYS[0] if GEMINI_KEYS else ""
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY", "").strip()
COHERE_KEY = os.getenv("COHERE_API_KEY", "").strip()

REPO_NAME = os.getenv("GITHUB_REPOSITORY", "JaibirKundu/Kotlin-AI-App-Factory")
DNA_FILE = "FACTORY_DNA.json"
BANNED_MODELS = set()

# 2. 10-Brain AI काउंसिल (आपके मूल 5 एजेंट्स + 5 नए 2050 सुपर-एजेंट्स)
AGENTS = {
    # आपके मूल 5 मास्टर एजेंट्स (100% सुरक्षित)
    "architect": "You are a Principal Android Software Architect. Design clean Kotlin data models and shared state for Jetpack Compose MVVM with offline-first Room/DataStore persistence.",
    "domain": "You are an Indian/Haryana Domain & Precision Math Engineer. Write exact offline calculation engines and logic (Kanal, Marla, Bigha, Biswa, Acre, Hectare, Murabba/Killa, Mandi Bhav, Govt schemes) with zero division-by-zero bugs.",
    "ui": "You are a Principal Jetpack Compose Material3 Designer. Use Royal Dark Emerald theme (#041F17 bg, #0AF2E4 cyan-emerald accent, #FFD700 royal gold highlights), glassmorphic cards, responsive layouts, and zero text overlap.",
    "redteam": "You are an Adversarial Android QA Engineer. Fix any NullPointerException, NumberFormatException, or DivisionByZero risk, add safe input validation, and harden runtime stability.",
    "surgeon": "You are a Kotlin & Gradle Build Surgeon. Fix the exact compiler error and return ONLY complete compilable Kotlin code without markdown fences.",
    # 5 नए 2050 सुपर-एजेंट्स (Additive Power)
    "voice_ai": "You are a Haryanvi & Hindi Voice-First Android Engineer. Integrate native Android TextToSpeech (hi-IN) and SpeechRecognizer voice input with clear Hindi/Haryanvi friendly prompts and graceful fallback.",
    "offline_llm": "You are an Edge-AI & Offline Intelligence Engineer. Build fast offline heuristic/rule-based smart assistants with seamless cloud AI sync fallback so the app works 100% without internet in rural areas.",
    "gis_satellite": "You are a Land GIS & GPS Survey Engineer. Write exact Haversine GPS area/perimeter calculation in Kotlin for walking around farm boundaries and converting square meters to Kanal, Marla, Bigha, and Acres.",
    "monetization": "You are an Android Growth & UPI/AdMob Architect. Add clean UPI Intent deep-linking (upi://pay) for optional Pro reports and non-intrusive banner placeholders without breaking free offline features.",
    "security_shield": "You are an Android AppSec & Anti-Tamper Engineer. Enforce safe SharedPreferences/DataStore handling, input sanitization, and zero hardcoded secrets."
}

# 3. आपका मूल सेल्फ-लर्निंग DNA इंजन
def load_dna():
    if os.path.exists(DNA_FILE):
        try:
            with open(DNA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "learned_rules": [
            "Strictly use package com.jaibir.aiapp",
            "Use androidx.compose.material3.* and Icons.Rounded.* only",
            "Never output TODO(), placeholder comments, or empty click handlers",
            "Always parse user numbers with toDoubleOrNull() ?: 0.0 and guard division by zero",
            "Support 100% offline usage with Royal Dark Emerald (#041F17) & Gold/Cyan accents"
        ],
        "model_stats": {},
        "total_builds": 0
    }

def update_dna(model_id=None, success=True, latency=0.0, lesson=None, build_done=False):
    dna = load_dna()
    if lesson and lesson not in dna["learned_rules"]:
        dna["learned_rules"].append(lesson)
        dna["learned_rules"] = dna["learned_rules"][-40:]
    if model_id:
        st = dna["model_stats"].setdefault(model_id, {"wins": 0, "fails": 0, "avg_sec": 12.0})
        if success:
            st["wins"] += 1
            st["avg_sec"] = round((st["avg_sec"] + latency) / 2, 2)
        else:
            st["fails"] += 1
    if build_done:
        dna["total_builds"] = dna.get("total_builds", 0) + 1
    with open(DNA_FILE, "w", encoding="utf-8") as f:
        json.dump(dna, f, indent=2, ensure_ascii=False)

# 4. आपका मूल लाइव GitHub Models रैंकिंग इंजन + हेल्थ मैप सिंक
def get_live_ranked_models():
    if not GH_TOKEN:
        return []
    stats = load_dna().get("model_stats", {})
    try:
        req = urllib.request.Request(
            "https://azure.com",
            headers={"Authorization": f"Bearer {GH_TOKEN}", "Accept": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=25) as r:
            catalog = json.loads(r.read().decode())
        if isinstance(catalog, dict):
            catalog = catalog.get("data", [])
        ranked = []
        for m in catalog:
            mid = m.get("name") or m.get("id", "")
            if not mid:
                continue
            low = mid.lower()
            if any(x in low for x in ["embed", "whisper", "tts", "dall-e", "nano", "3b", "8b"]):
                continue
            base = 15 if any(k in low for k in ["coder", "r1", "o1", "o3", "4o", "sonnet", "70b", "large", "pro"]) else 5
            st = stats.get(mid, {"wins": 0, "fails": 0, "avg_sec": 12.0})
            score = base + (st["wins"] * 4) - (st["fails"] * 5) - (st["avg_sec"] * 0.1)
            ranked.append((score, mid))
        ranked.sort(key=lambda x: x[0], reverse=True)
        return [mid for _, mid in ranked]
    except Exception:
        return ["gpt-4o", "DeepSeek-R1", "Llama-3.3-70B-Instruct"]

LIVE_MODELS = get_live_ranked_models()

# 5. आपका मूल Kotlin AST सिंटैक्स वेरिफायर
def verify_kotlin_ast(code, pkg="com.jaibir.aiapp"):
    if not code or len(code) < 150 or pkg not in code:
        return False
    if any(b in code for b in ["TODO()", "// ...", "/* ... */", "NotImplementedError"]):
        return False
    return code.count("{") == code.count("}") and code.count("(") == code.count(")")

def _clean_code(raw):
    return re.sub(r"^```[a-zA-Z]*\n?|```$", "", raw.strip(), flags=re.MULTILINE).strip()

# 6. महाशक्तिशाली Multi-Swarm run_agent (GitHub Models + All 5 Gemini Keys + OpenRouter + Mistral + Cohere)
def run_agent(agent_key, prompt, slot=0, check_kt=True):
    rules = "\n".join(f"- {r}" for r in load_dna()["learned_rules"])
    sys_msg = f"{AGENTS.get(agent_key, AGENTS['ui'])}\n\nPERMANENT FACTORY DNA:\n{rules}"

    # Tier 1: आपकी मूल GitHub Models AI काउंसिल
    active = [m for m in LIVE_MODELS if m not in BANNED_MODELS]
    if active and GH_TOKEN:
        ordered = active[slot % len(active):] + active[:slot % len(active)]
        for mid in ordered:
            t0 = time.time()
            try:
                payload = {
                    "model": mid,
                    "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": prompt}],
                    "temperature": 0.1
                }
                req = urllib.request.Request(
                    "https://azure.com",
                    data=json.dumps(payload).encode(),
                    headers={"Authorization": f"Bearer {GH_TOKEN}", "Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=110) as r:
                    raw = json.loads(r.read().decode())["choices"][0]["message"]["content"]
                clean = _clean_code(raw)
                if check_kt and not verify_kotlin_ast(clean):
                    update_dna(mid, success=False)
                    continue
                dt = time.time() - t0
                update_dna(mid, success=True, latency=dt)
                print(f"⚡ [{agent_key.upper()} -> {mid}] PASSED in {dt:.1f}s")
                return clean
            except Exception as e:
                update_dna(mid, success=False)
                BANNED_MODELS.add(mid)
                print(f"🚫 [{mid}] Banned: {e}")

    # Tier 2: सभी 5 Gemini Keys (Auto-Rotation Failover)
    if GEMINI_KEYS:
        rotated_gkeys = GEMINI_KEYS[slot % len(GEMINI_KEYS):] + GEMINI_KEYS[:slot % len(GEMINI_KEYS)]
        for idx, gkey in enumerate(rotated_gkeys):
            t0 = time.time()
            try:
                url = f"https://googleapis.com{gkey}"
                payload = {"contents": [{"parts": [{"text": f"{sys_msg}\n\n{prompt}"}]}]}
                req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=110) as r:
                    raw = json.loads(r.read().decode())["candidates"][0]["content"]["parts"][0]["text"]
                clean = _clean_code(raw)
                if check_kt and not verify_kotlin_ast(clean):
                    continue
                dt = time.time() - t0
                update_dna(f"gemini-2.5-key-{idx}", success=True, latency=dt)
                print(f"💎 [{agent_key.upper()} -> Gemini-Key-{idx}] PASSED in {dt:.1f}s")
                return clean
            except Exception as e:
                print(f"⚠️ Gemini-Key-{idx} fallback: {e}")

    # Tier 3: OpenRouter Free Swarm Backup
    if OPENROUTER_KEY:
        t0 = time.time()
        try:
            payload = {
                "model": "openrouter/free",
                "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": prompt}],
                "temperature": 0.1
