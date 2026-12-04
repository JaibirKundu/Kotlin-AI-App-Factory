import json
import os
import re
import time
import urllib.request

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
NASA_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY").strip()
DNA_FILE = "FACTORY_DNA.json"
BANNED_MODELS = set()

AGENTS = {
    "architect": (
        "You are a Principal Android Software Architect. Design clean Kotlin"
        " data models and modular Jetpack Compose architecture."
    ),
    "domain": (
        "You are an Indian/Haryana Domain & Precision Math Engineer. Write exact"
        " offline calculation engines (Karam/Kanal/Marla/Bigha, GST, Mandi"
        " rates)."
    ),
    "ui": (
        "You are a Principal Jetpack Compose Material3 Designer. Use Royal Dark"
        " Emerald theme (#041E17) with Royal Gold (#F59E0B) accents."
    ),
    "surgeon": (
        "You are a Kotlin & Gradle Build Surgeon. Fix exact compiler errors and"
        " return ONLY complete compilable Kotlin code."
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
          "Always parse user numbers with toDoubleOrNull() ?: 0.0",
      ],
      "model_stats": {},
      "total_builds": 0,
  }


def update_dna(
    model_id: str | None = None,
    success: bool = True,
    latency: float = 0.0,
    build_inc: int = 0,
):
  dna = load_dna()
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
  snippets = []
  try:
    url = "https://open-meteo.com"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
      cw = json.loads(r.read().decode("utf-8")).get("current_weather", {})
      if cw:
        snippets.append(f"Haryana Live Temp: {cw.get('temperature')}°C")
  except Exception:
    pass
  return (
      " | ".join(snippets) if snippets else "Offline Sovereign Mode (Haryana)"
  )


def verify_kotlin_ast(code: str, pkg: str = "com.jaibir.aiapp") -> bool:
  if not code or len(code) < 150 or pkg not in code:
    return False
  python_markers = [
      "import os",
      "import json",
      "def ",
      "except Exception:",
      "os.getenv(",
      "elif ",
  ]
  if any(m in code for m in python_markers):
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

  if GEMINI_KEYS:
    for idx, gkey in enumerate(GEMINI_KEYS):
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
          update_dna(
              f"{gmodel}-key-{idx}",
              success=True,
              latency=time.time() - t0,
              build_inc=1,
          )
          return clean
        except Exception:
          pass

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
          continue
        update_dna(
            or_model, success=True, latency=time.time() - t0, build_inc=1
        )
        return clean
      except Exception:
        BANNED_MODELS.add(or_model)

  if MISTRAL_KEY:
    t0 = time.time()
    try:
      payload = {
          "model": "codestral-latest",
          "messages": [
              {"role": "system", "content": sys_msg},
              {"role": "user", "content": prompt},
          ],
          "temperature": 0.1,
      }
      req = urllib.request.Request(
          "https://mistral.ai",
          data=json.dumps(payload).encode("utf-8"),
          headers={
              "Authorization": f"Bearer {MISTRAL_KEY}",
              "Content-Type": "application/json",
          },
      )
      with urllib.request.urlopen(req, timeout=110) as r:
        raw = json.loads(r.read().decode("utf-8"))["choices"][0]["message"][
            "content"
        ]
      clean = clean_code(raw)
      if check_kt and not verify_kotlin_ast(clean):
        return None
      update_dna(
          "codestral-latest",
          success=True,
          latency=time.time() - t0,
          build_inc=1,
      )
      return clean
    except Exception:
      pass

  return None


def convene_10_brain_council(
    issue_title: str, issue_body: str, comment_body: str
) -> dict:
  live_ctx = fetch_live_context()
  plan = run_agent(
      "architect",
      f"App: {issue_title}. {issue_body} {comment_body}. Context: {live_ctx}",
      check_kt=False,
  )
  return {
      "status": "approved",
      "title": issue_title,
      "plan": plan or "Clean Jetpack Compose app",
      "telemetry": live_ctx,
  }
