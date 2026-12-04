import os
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# ==============================================================================
# KALKI-2050 SOVEREIGN 10-BRAIN AI COUNCIL & SELF-EVOLVING DNA ENGINE (2026)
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

REPO_NAME = os.getenv("GITHUB_REPOSITORY", "JaibirKundu/Kotlin-AI-App-Factory")
DNA_FILE = "FACTORY_DNA.json"
BANNED_MODELS = set()

# 10-Brain AI काउंसिल (5 कोर इंजीनियर्स + 5 हरियाणा/इंडिया 2050 सुपर-पावर एजेंट्स)
AGENTS = {
    # 5 कोर इंजीनियर्स
    "architect": "You are a Principal Android Software Architect. Design clean Kotlin data models, MVVM ViewModel states, and shared state for com.jaibir.aiapp.",
    "domain": "You are an Indian/Haryana Domain & Precision Math Engineer. Write exact offline calculation engines (Kanal, Marla, Bigha, Biswa, Acre/Killa, Murabba) and financial/unit logic.",
    "ui": "You are a Principal Jetpack Compose Material3 Designer. Use Royal Dark Emerald theme (#041E17 bg, #0A2E24 cards, #F59E0B gold accents) with smooth animations and zero placeholders.",
    "redteam": "You are an Adversarial Android QA Engineer. Fix any NullPointerException, NumberFormatException, division-by-zero, or Coroutine exception.",
    "surgeon": "You are a Kotlin & Gradle Build Surgeon. Fix exact compiler errors and return ONLY complete compilable Kotlin code without markdown fences.",
    # 5 सुपर-पावर एजेंट्स
    "voice_ai": "You are a Haryanvi & Hindi Voice-First Android Engineer. Integrate native Android TextToSpeech (hi-IN) and SpeechRecognizer with bilingual Hindi/English toggle.",
    "offline_llm": "You are an Edge-AI & Offline Intelligence Engineer. Build fast offline DataStore caching and heuristic/rule-based smart assistants that work with zero internet.",
    "gis_satellite": "You are a Land GIS & GPS Survey Engineer. Write exact Haversine GPS area/perimeter calculation in Kotlin and integrate real no-key NASA POWER & Open-Meteo APIs.",
    "monetization": "You are an Android Growth & UPI/AdMob Architect. Add clean UPI Intent deep-linking (upi://pay) and export/share PDF or WhatsApp summary cards.",
    "security_shield": "You are an Android AppSec & Anti-Tamper Engineer. Enforce Global UncaughtExceptionHandler Crash-Shield and safe DataStore encryption."
}


def load_dna() -> dict:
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
            "Support 100% offline usage with Royal Dark Emerald (#041E17) & Royal Gold (#F59E0B) accents"
        ],
        "model_stats": {},
        "total_builds": 0
    }


def update_dna(model_id: str | None = None, success: bool = True, latency: float = 0.0, lesson: str | None = None, build_done: bool = False):
    dna = load_dna()
    if lesson and lesson not in dna.get("learned_rules", []):
        dna.setdefault("learned_rules", []).append(lesson)
        dna["learned_rules"] = dna["learned_rules"][-40:]
    if model_id:
        st = dna.setdefault("model_stats", {}).setdefault(model_id, {"wins": 0, "fails": 0, "avg_sec": 12.0})
        if success:
            st["wins"] += 1
            st["avg_sec"] = round((st["avg_sec"] + latency) / 2, 2)
        else:
            st["fails"] += 1
    if build_done:
        dna["total_builds"] = dna.get("total_builds", 0) + 1
    with open(DNA_FILE, "w", encoding="utf-8") as f:
        json.dump(dna, f, indent=2, ensure_ascii=False)


def get_live_ranked_models() -> list[str]:
    if not GH_TOKEN:
        return ["gpt-6.2-sol", "DeepSeek-V4-Pro"]
    stats = load_dna().get("model_stats", {})
    try:
        req = urllib.request.Request(
            "https://github.ai",
            headers={"Authorization": f"Bearer {GH_TOKEN}", "Accept": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=20) as r:
            catalog = json.loads(r.read().decode("utf-8"))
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
            base = 15 if any(k in low for k in ["coder", "v4", "6.2", "carbon", "sonnet", "70b", "large", "pro"]) else 5
            st = stats.get(mid, {"wins": 0, "fails": 0, "avg_sec": 12.0})
            score = base + (st["wins"] * 4) - (st["fails"] * 5) - (st["avg_sec"] * 0.1)
            ranked.append((score, mid))
        ranked.sort(key=lambda x: x[0], reverse=True)
        res = [mid for _, mid in ranked]
        return res if res else ["gpt-6.2-sol", "DeepSeek-V4-Pro"]
    except Exception:
        return ["gpt-6.2-sol", "DeepSeek-V4-Pro"]


LIVE_MODELS = get_live_ranked_models()


def verify_kotlin_ast(code: str, pkg: str = "com.jaibir.aiapp") -> bool:
    if not code or len(code) < 120 or pkg not in code:
        return False
    if any(b in code for b in ["TODO()", "// ...", "/* ... */", "NotImplementedError"]):
        return False
    return code.count("{") == code.count("}") and code.count("(") == code.count(")")


def clean_code(raw: str) -> str:
    text = raw.strip()
    text = re.sub(r"^```[a-zA-Z0-9_-]*\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def run_agent(agent_key: str, prompt: str, slot: int = 0, check_kt: bool = True) -> str | None:
    rules = "\n".join(f"- {r}" for r in load_dna().get("learned_rules", []))
    sys_msg = f"{AGENTS.get(agent_key, AGENTS['ui'])}\n\nPERMANENT FACTORY DNA:\n{rules}"

    # Tier 1: सभी 5 Gemini Keys (Auto-Rotation 2026 Models)
    if GEMINI_KEYS:
        rotated_gkeys = GEMINI_KEYS[slot % len(GEMINI_KEYS):] + GEMINI_KEYS[:slot % len(GEMINI_KEYS)]
        for idx, gkey in enumerate(rotated_gkeys):
            for gmodel in ["gemini-4-carbon", "gemini-3.8-flash"]:
                t0 = time.time()
                try:
                    url = f"https://googleapis.com{gmodel}:generateContent?key={gkey}"
                    payload = {"contents": [{"parts": [{"text": f"{sys_msg}\n\n{prompt}"}]}]}
                    req = urllib.request.Request(
                        url,
                        data=json.dumps(payload).encode("utf-8"),
                        headers={"Content-Type": "application/json"}
                    )
                    with urllib.request.urlopen(req, timeout=110) as r:
                        raw = json.loads(r.read().decode("utf-8"))["candidates"][0]["content"]["parts"][0]["text"]
                    clean = clean_code(raw)
                    if check_kt and not verify_kotlin_ast(clean):
                        continue
                    dt = time.time() - t0
                    update_dna(f"{gmodel}-key-{idx}", success=True, latency=dt)
                    print(f"[{agent_key.upper()}] -> {gmodel} PASSED in {dt:.1f}s")
                    return clean
                except Exception as e:
                    print(f"Gemini-{idx} ({gmodel}) fallback: {e}")

    # Tier 2: OpenRouter Multi-Brain (DeepSeek V4 Pro & GPT-6.2 Sol)
    if OPENROUTER_KEY:
        for or_model in ["deepseek/deepseek-v4-pro", "openai/gpt-6.2-sol", "openrouter/free"]:
            if or_model in BANNED_MODELS:
                continue
            t0 = time.time()
            try:
                payload = {
                    "model": or_model,
                    "messages": [
                        {"role": "system", "content": sys_msg},
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.1
                }
                req = urllib.request.Request(
                    "https://openrouter.ai",
                    data=json.dumps(payload).encode("utf-8"),
                    headers={
                        "Authorization": f"Bearer {OPENROUTER_KEY}",
                        "Content-Type": "application/json"
                    }
                )
                with urllib.request.urlopen(req, timeout=110) as r:
                    raw = json.loads(r.read().decode("utf-8"))["choices"][0]["message"]["content"]
                clean = clean_code(raw)
                if check_kt and not verify_kotlin_ast(clean):
                    update_dna(or_model, success=False)
                    continue
                dt = time.time() - t0
                update_dna(or_model, success=True, latency=dt)
                print(f"[{agent_key.upper()}] -> OpenRouter/{or_model} PASSED in {dt:.1f}s")
                return clean
            except Exception as e:
                update_dna(or_model, success=False)
                BANNED_MODELS.add(or_model)
                print(f"OpenRouter {or_model} fallback: {e}")

    # Tier 3: Mistral Codestral Specialist
    if MISTRAL_KEY:
        t0 = time.time()
