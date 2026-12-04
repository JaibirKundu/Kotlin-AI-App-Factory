from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import time
import urllib.request

# ==============================================================================
# KALKI-2050 SOVEREIGN 10-BRAIN AI COUNCIL & SELF-EVOLVING DNA ENGINE (2026)
# ==============================================================================

GH_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
GEMINI_KEYS = [
    k.strip()
    for k in [
        os.getenv("GEMINI_API_KEY", ""),
        os.getenv("GEMINI_API_KEY_1", ""),
        os.getenv("GEMINI_API_KEY_2", ""),
        os.getenv("GEMINI_API_KEY_3", ""),
        os.getenv("GEMINI_API_KEY_4", ""),
    ]
    if k.strip()
]

OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY", "").strip()
COHERE_KEY = os.getenv("COHERE_API_KEY", "").strip()
NASA_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY").strip()

REPO_NAME = os.getenv("GITHUB_REPOSITORY", "JaibirKundu/Kotlin-AI-App-Factory")
DNA_FILE = "FACTORY_DNA.json"
BANNED_MODELS = set()

# 10-Brain AI काउंसिल (Haryana & Precision Tech Focus)
AGENTS = {
    "architect": (
        "You are a Principal Android Software Architect. Design clean Kotlin"
        " data models, MVVM ViewModel state, and modular Jetpack Compose"
        " architecture."
    ),
    "domain": (
        "You are an Indian/Haryana Domain & Precision Math Engineer. Write exact"
        " offline calculation engines (Karam/Kanal/Marla/Bigha, GST, Mandi"
        " rates, Agri-weather)."
    ),
    "ui": (
        "You are a Principal Jetpack Compose Material3 Designer. Use Royal Dark"
        " Emerald theme (#041E17) with Royal Gold (#F59E0B) accents and"
        " responsive cards."
    ),
    "redteam": (
        "You are an Adversarial Android QA Engineer. Fix any"
        " NullPointerException, NumberFormatException, division by zero, and"
        " edge-case crashes."
    ),
    "surgeon": (
        "You are a Kotlin & Gradle Build Surgeon. Fix exact compiler errors and"
        " return ONLY complete compilable Kotlin code."
    ),
    "voice_ai": (
        "You are a Haryanvi & Hindi Voice-First Android Engineer. Integrate"
        " native Android TextToSpeech (hi-IN) and clean voice feedback."
    ),
    "offline_llm": (
        "You are an Edge-AI & Offline Intelligence Engineer. Build fast"
        " offline state caching and heuristic fallback logic."
    ),
    "gis_satellite": (
        "You are a Land GIS & GPS Survey Engineer. Write exact Haversine GPS"
        " area/perimeter calculation in Kotlin."
    ),
    "monetization": (
        "You are an Android Growth & UPI Architect. Add clean UPI Intent"
        " deep-linking (upi://pay) and shareable receipt formatting."
    ),
    "security_shield": (
        "You are an Android AppSec & Anti-Tamper Engineer. Enforce Global"
        " UncaughtExceptionHandler Crash Shield and input sanitization."
    ),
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
          (
              "Always parse user numbers with toDoubleOrNull() ?: 0.0 and guard"
              " division by zero"
          ),
          (
              "Support 100% offline usage with Royal Dark Emerald (#041E17) &"
              " Royal Gold (#F59E0B) accents"
          ),
      ],
      "model_stats": {},
      "total_builds": 0,
  }


def update_dna(
    model_id: str | None = None,
    success: bool = True,
    latency: float = 0.0,
    lesson: str | None = None,
    build_inc: int = 0,
):
  dna = load_dna()
  if lesson and lesson not in dna.get("learned_rules", []):
    dna.setdefault("learned_rules", []).append(lesson)
    dna["learned_rules"] = dna["learned_rules"][-40:]
  if model_id:
    st = dna.setdefault("model_stats", {}).setdefault(
        model_id, {"wins": 0, "fails": 0, "avg_sec": 12.0}
    )
    if success:
      st["wins"] += 1
      st["avg_sec"] = round((st["avg_sec"] + latency) / 2, 2)
    else:
      st["fails"] += 1
  if build_inc:
    dna["total_builds"] = dna.get("total_builds", 0) + build_inc
  with open(DNA_FILE, "w", encoding="utf-8") as f:
    json.dump(dna, f, indent=2, ensure_ascii=False)


def fetch_live_context() -> str:
  """NASA + Open-Meteo लाइव डेटा फ़ेच करता है (बिना किसी क्रैश के)"""
  snippets = []
  try:
    # Open-Meteo Haryana (Rohtak/Hisar) Live Weather
    url = "https://open-meteo.com"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
      data = json.loads(r.read().decode("utf-8"))
      cw = data.get("current_weather", {})
      if cw:
        snippets.append(
            f"Haryana Live Temp: {cw.get('temperature')}°C, Wind:"
            f" {cw.get('windspeed')} km/h"
        )
  except Exception:
    pass

  try:
    # NASA APOD / Space Telemetry
    url = f"https://nasa.gov{NASA_KEY}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
      data = json.loads(r.read().decode("utf-8"))
      if data.get("title"):
        snippets.append(f"NASA Feed: {data.get('title')}")
  except Exception:
    pass

  return (
      " | ".join(snippets)
      if snippets
      else "Offline Sovereign Mode Ready (Haryana/India)"
  )


def verify_kotlin_ast(code: str, pkg: str = "com.jaibir.aiapp") -> bool:
  """सख्त सुरक्षा गार्ड: यह Python कोड को .kt फ़ाइल में सेव होने से 100% रोकता है"""
  if not code or len(code) < 150 or pkg not in code:
    return False
  # Python कोड ब्लॉक करें
  python_markers = [
      "import os",
      "import json",
      "def ",
      "except Exception:",
      "os.getenv(",
      "elif ",
      "__name__",
  ]
  if any(m in code for m in python_markers):
    print("🚫 SECURITY BLOCK: Python code detected inside Kotlin output!")
    return False
  # अधूरा कोड ब्लॉक करें
  if any(
      b in code for b in ["TODO()", "// ...", "/* ... */", "NotImplementedError"]
  ):
    return False
  return code.count("{") == code.count("}") and code.count("(") == code.count(
      ")"
  )


def clean_code(raw: str) -> str:
  text = raw.strip()
  text = re.sub(r"^```[a-zA-Z0-9_-]*\n?", "", text)
  text = re.sub(r"\n?```$", "", text)
  return text.strip()


def run_agent(
    agent_key: str, prompt: str, slot: int = 0, check_kt: bool = True
) -> str | None:
  rules = "\n- ".join(load_dna().get("learned_rules", []))
  sys_msg = (
      f"{AGENTS.get(agent_key, AGENTS['ui'])}\n\nPERMANENT FACTORY DNA:\n-"
      f" {rules}"
  )

  # Tier 1: 5 Gemini Keys Auto-Rotation
  if GEMINI_KEYS:
    rotated_gkeys = (
        GEMINI_KEYS[slot % len(GEMINI_KEYS) :]
        + GEMINI_KEYS[: slot % len(GEMINI_KEYS)]
    )
    for idx, gkey in enumerate(rotated_gkeys):
      for gmodel in ["gemini-2.5-flash", "gemini-2.0-flash"]:
        t0 = time.time()
        try:
          url = f"https://googleapis.com{gmodel}:generateContent?key={gkey}"
          payload = {"contents": [{"parts": [{"text": f"{sys_msg}\n\n{prompt}"}]}]}
          req = urllib.request.Request(
              url,
              data=json.dumps(payload).encode("utf-8"),
              headers={"Content-Type": "application/json"},
          )
          with urllib.request.urlopen(req, timeout=110) as r:
            raw = json.loads(r.read().decode("utf-8"))["candidates"][0][
                "content"
            ]["parts"][0]["text"]
          clean = clean_code(raw)
          if check_kt and not verify_kotlin_ast(clean):
            continue
          dt = time.time() - t0
          update_dna(
              f"{gmodel}-key-{idx}", success=True, latency=dt, build_inc=1
          )
          print(f"✅ [{agent_key.upper()}] -> {gmodel} PASSED in {dt:.1f}s")
          return clean
        except Exception as e:
          print(f"⚠️ Gemini-{idx} ({gmodel}) fallback: {e}")

  # Tier 2: OpenRouter Multi-Brain (DeepSeek & GPT)
  if OPENROUTER_KEY:
    for or_model in [
        "deepseek/deepseek-chat",
        "openai/gpt-4o-mini",
        "openrouter/free",
    ]:
      if or_model in BANNED_MODELS:
        continue
      t0 = time.time()
      try:
        payload = {
            "model": or_model,
            "messages": [
                {"role": "system", "content": sys_msg},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.1,
        }
        req = urllib.request.Request(
            "https://openrouter.ai",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {OPENROUTER_KEY}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=110) as r:
          raw = json.loads(r.read().decode("utf-8"))["choices"][0]["message"][
              "content"
          ]
        clean = clean_code(raw)
        if check_kt and not verify_kotlin_ast(clean):
          update_dna(or_model, success=False)
          continue
        dt = time.time() - t0
        update_dna(or_model, success=True, latency=dt, build_inc=1)
        print(f"✅ [{agent_key.upper()}] -> OpenRouter/{or_model} PASSED in {dt:.1f}s")
        return clean
      except Exception as e:
        update_dna(or_model, success=False)
        BANNED_MODELS.add(or_model)
        print(f"⚠️ OpenRouter ({or_model}) fallback: {e}")

  # Tier 3: Mistral Codestral Specialist
