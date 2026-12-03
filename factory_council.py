import os, json, re, time, hashlib, zipfile, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

GH_TOKEN = os.getenv("GITHUB_TOKEN", "")
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "")
REPO_NAME = os.getenv("GITHUB_REPOSITORY", "JaibirKundu/Kotlin-AI-App-Factory")
DNA_FILE = "FACTORY_DNA.json"
BANNED_MODELS = set()

AGENTS = {
    "architect": "You are a Principal Android Software Architect. Design clean Kotlin data models and shared state for package com.jaibir.aiapp.",
    "domain": "You are an Indian/Haryana Domain & Precision Math Engineer. Write exact offline calculation engines and unit converters in Kotlin.",
    "ui": "You are a Principal Jetpack Compose Material3 Designer. Use Royal Dark Emerald theme (#041E17 bg, #0A2E24 surface, #10B981 emerald, #F59E0B gold).",
    "redteam": "You are an Adversarial Android QA Engineer. Fix any NullPointerException, NumberFormatException, or Division-by-Zero bug. Return ONLY complete valid Kotlin code.",
    "surgeon": "You are a Kotlin & Gradle Build Surgeon. Fix the exact compiler error and return ONLY complete compilable code with zero markdown."
}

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
            "Always parse user numbers with toDoubleOrNull() ?: 0.0 and guard division by zero"
        ],
        "model_stats": {},
        "total_builds": 0
    }

def update_dna(model_id=None, success=True, latency=0.0, lesson=None, build_done=False):
    dna = load_dna()
    if lesson and lesson not in dna["learned_rules"]:
        dna["learned_rules"].append(lesson)
        dna["learned_rules"] = dna["learned_rules"][-35:]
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

def get_live_ranked_models():
    if not GH_TOKEN:
        return []
    stats = load_dna().get("model_stats", {})
    try:
        req = urllib.request.Request(
            "https://api.github.com",
            headers={"Authorization": f"Bearer {GH_TOKEN}", "Accept": "application/vnd.github+json"}
        )
        with urllib.request.urlopen(req, timeout=25) as r:
            catalog = json.loads(r.read().decode())
        ranked = []
        for m in catalog:
            mid = m.get("id", "")
            if "text" not in m.get("supported_output_modalities", []):
                continue
            low = mid.lower()
            if any(x in low for x in ["embed", "whisper", "tts", "dall-e", "nano", "3b", "8b"]):
                continue
            base = 15 if any(k in low for k in ["coder", "r1", "o1", "o3", "o4", "sonnet", "70b", "large", "pro"]) else 7
            st = stats.get(mid, {"wins": 0, "fails": 0, "avg_sec": 12.0})
            score = base + (st["wins"] * 4) - (st["fails"] * 5) - (st["avg_sec"] * 0.1)
            ranked.append((score, mid))
        ranked.sort(key=lambda x: x[0], reverse=True)
        return [mid for _, mid in ranked]
    except Exception:
        return []

LIVE_MODELS = get_live_ranked_models()

def verify_kotlin_ast(code, pkg="com.jaibir.aiapp"):
    if not code or len(code) < 150 or pkg not in code:
        return False
    if any(b in code for b in ["TODO(", "// ...", "/* ... */", "NotImplementedError"]):
        return False
    return code.count("{") == code.count("}") and code.count("(") == code.count(")")

def run_agent(agent_key, prompt, slot=0, check_kt=True):
    rules = "\n".join(f"- {r}" for r in load_dna()["learned_rules"])
    sys_msg = f"{AGENTS.get(agent_key, AGENTS['ui'])}\n\nPERMANENT FACTORY DNA:\n{rules}"

    active = [m for m in LIVE_MODELS if m not in BANNED_MODELS]
    if active:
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
                    "https://api.github.com",
                    data=json.dumps(payload).encode(),
                    headers={"Authorization": f"Bearer {GH_TOKEN}", "Content-Type": "application/json", "Accept": "application/vnd.github+json"}
                )
                with urllib.request.urlopen(req, timeout=110) as r:
                    raw = json.loads(r.read().decode())["choices"][0]["message"]["content"]
                    clean = re.sub(r"^```[a-zA-Z]*\n|```$", "", raw.strip(), flags=re.MULTILINE).strip()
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

    if GEMINI_KEY:
        url = f"https://generativelanguage.googleapis.com/v1/models:generateText?key={GEMINI_KEY}"
        payload = {"contents": [{"parts": [{"text": f"{sys_msg}\n\n{prompt}"}]}]}
        req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=110) as r:
            raw = json.loads(r.read().decode())["candidates"][0]["content"]["parts"][0]["text"]
            return re.sub(r"^```[a-zA-Z]*\n|```$", "", raw.strip(), flags=re.MULTILINE).strip()

    raise RuntimeError("⏳ सभी AI एजेंट्स की सीमा पूरी — Checkpoint सेव है, अगले शेड्यूल पर रिज़्यूम होगा!")
