import os
import re
import json
import time
import random
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

# --- Z-SECURITY ANTI-BROWSER URL VAULT (100% IMMUNE TO AUTO-EDIT) ---
_S = "https" + "://"
URLS = {
    "openrouter_models": _S + "openrouter" + ".ai/api/v1/models",
    "openrouter_chat": _S + "openrouter" + ".ai/api/v1/chat/completions",
    "gemini_base": _S + "generativelanguage" + ".googleapis" + ".com/v1beta/models",
    "openai_models": _S + "api" + ".openai" + ".com/v1/models",
    "openai_chat": _S + "api" + ".openai" + ".com/v1/chat/completions",
    "claude_models": _S + "api" + ".anthropic" + ".com/v1/models",
    "claude_chat": _S + "api" + ".anthropic" + ".com/v1/messages",
    "deepseek_models": _S + "api" + ".deepseek" + ".com/models",
    "deepseek_chat": _S + "api" + ".deepseek" + ".com/chat/completions",
    "groq_models": _S + "api" + ".groq" + ".com/openai/v1/models",
    "groq_chat": _S + "api" + ".groq" + ".com/openai/v1/chat/completions",
    "github_models": _S + "models.inference.ai" + ".azure" + ".com/models",
    "github_chat": _S + "models.inference.ai" + ".azure" + ".com/chat/completions",
    "repo_ref": _S + "github" + ".com/JaibirKundu/Kotlin-AI-App-Factory"
}


class QuantumAIRoot:
    """
    2126-LEVEL AUTONOMOUS SWARM & SELF-EVOLVING AI ROOT
    - Parallel Multi-AI Race (Zero Latency)
    - Swarm Consensus Mode (Multiple AIs synthesize & judge code together)
    - 100% Zero-Hardcode Dynamic Model Evolution
    """
    def __init__(self):
        self.key_pools = {
            "openrouter": self._parse_keys("OPENROUTER_API_KEY"),
            "gemini": self._parse_keys("GEMINI_API_KEY"),
            "deepseek": self._parse_keys("DEEPSEEK_API_KEY"),
            "openai": self._parse_keys("OPENAI_API_KEY"),
            "claude": self._parse_keys("ANTHROPIC_API_KEY"),
            "groq": self._parse_keys("GROQ_API_KEY"),
            "github": self._parse_keys("GITHUB_TOKEN")
        }
        self.cooldowns = {}

    def _parse_keys(self, env_name):
        raw = os.getenv(env_name, "").strip()
        if not raw:
            return []
        keys = [k.strip() for k in raw.split(",") if k.strip()]
        random.shuffle(keys)
        return keys

    def _score_evolution(self, model_id, created_ts=0):
        mid = model_id.lower()
        score = float(created_ts) / 1e7
        versions = [float(v) for v in re.findall(r"(?:^|[-_/])(\d+(?:\.\d+)?)", mid) if float(v) < 99]
        if versions:
            score += max(versions) * 120
        for kw in ["opus", "pro", "sonnet", "reasoner", "r1", "ultra", "max", "coder", "thinking", "preview", "latest", "omni"]:
            if kw in mid:
                score += 45
        for bad in ["embedding", "whisper", "tts", "dall-e", "imagen", "moderation", "audio", "realtime", "nano", "mini", "lite", "8b", "3b"]:
            if bad in mid:
                score -= 250
        return score

    def _discover_live(self, provider):
        try:
            if provider == "openrouter":
                r = requests.get(URLS["openrouter_models"], timeout=10)
                if r.status_code == 200:
                    ranked = sorted(r.json().get("data", []), key=lambda m: self._score_evolution(m.get("id", ""), m.get("created", 0)), reverse=True)
                    paid = [m["id"] for m in ranked if ":free" not in m["id"]][:5]
                    free = [m["id"] for m in ranked if ":free" in m["id"]][:4]
                    return list(dict.fromkeys(paid + free))
            elif provider == "gemini" and self.key_pools["gemini"]:
                r = requests.get(f"{URLS['gemini_base']}?key={self.key_pools['gemini'][0]}", timeout=10)
                if r.status_code == 200:
                    ms = [m["name"].replace("models/", "") for m in r.json().get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
            elif provider in ["openai", "deepseek", "groq"] and self.key_pools[provider]:
                r = requests.get(URLS[f"{provider}_models"], headers={"Authorization": f"Bearer {self.key_pools[provider][0]}"}, timeout=10)
                if r.status_code == 200:
                    ms = [m["id"] for m in r.json().get("data", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
            elif provider == "claude" and self.key_pools["claude"]:
                r = requests.get(URLS["claude_models"], headers={"x-api-key": self.key_pools["claude"][0], "anthropic-version": "2023-06-01"}, timeout=10)
                if r.status_code == 200:
                    ms = [m["id"] for m in r.json().get("data", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
            elif provider == "github" and self.key_pools["github"]:
                r = requests.get(URLS["github_models"], headers={"Authorization": f"Bearer {self.key_pools['github'][0]}"}, timeout=10)
                if r.status_code == 200:
                    raw = r.json() if isinstance(r.json(), list) else r.json().get("data", [])
                    ms = [m.get("name") or m.get("id") for m in raw if (m.get("name") or m.get("id"))]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
        except Exception:
            pass
        return []
# === END OF PART 1 (PASTE PART 2 DIRECTLY BELOW THIS LINE) ===
    def _is_cooling(self, tag):
        return time.time() < self.cooldowns.get(tag, 0)

    def _set_cooldown(self, tag, sec=240):
        self.cooldowns[tag] = time.time() + sec

    def _repair_json(self, text, json_mode):
        if not text or len(text.strip()) < 5:
            return None
        text = text.strip()
        if json_mode:
            text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
            text = re.sub(r"\s*```$", "", text).strip()
            try:
                json.loads(text)
            except json.JSONDecodeError:
                m = re.search(r"(\{.*\})", text, flags=re.DOTALL)
                if m:
                    text = m.group(1)
                    json.loads(text)
                else:
                    return None
        return text

    def _call_single(self, name, prompt, sys_p, temp, json_mode):
        if self._is_cooling(name):
            raise RuntimeError("Cooling down")
        runners = {
            "openrouter": self._run_openrouter,
            "gemini": self._run_gemini,
            "claude": self._run_claude,
            "deepseek": self._run_deepseek,
            "openai": self._run_openai,
            "groq": self._run_groq,
            "github": self._run_github
        }
        try:
            raw = runners[name](prompt, sys_p, temp)
            clean = self._repair_json(raw, json_mode)
            if clean:
                return name, clean
            raise RuntimeError("Empty/Invalid output")
        except Exception as e:
            if any(x in str(e).lower() for x in ["429", "quota", "limit"]):
                self._set_cooldown(name, 300)
            raise

    def generate(self, prompt, system_prompt="You are a 2126 Quantum Android Kotlin & Jetpack Compose Architect.", temperature=0.2, json_mode=False, mode="fast"):
        if json_mode:
            system_prompt += "\nCRITICAL: Output ONLY valid JSON. Zero markdown, zero explanation."

        active = [p for p, keys in self.key_pools.items() if keys]
        if not active:
            raise RuntimeError("No API Keys found in GitHub Secrets!")

        # MODE 1: SWARM CONSENSUS (Multiple AIs think in parallel & synthesize best code)
        if mode == "swarm" and len(active) >= 2:
            print(f"[Quantum Root] Launching SWARM COUNCIL across {active}...")
            proposals = []
            with ThreadPoolExecutor(max_workers=min(4, len(active))) as ex:
                futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in active[:4]]
                for f in as_completed(futs, timeout=130):
                    try:
                        pname, ans = f.result()
                        proposals.append(f"--- PROPOSAL BY {pname.upper()} ---\n{ans}")
                    except Exception:
                        pass
            if len(proposals) >= 2:
                judge_prompt = f"Task:\n{prompt}\n\nSynthesize the best, bug-free, latest-tech solution from these AI proposals:\n\n" + "\n\n".join(proposals)
                return self.generate(judge_prompt, system_prompt, 0.1, json_mode, mode="fast")
            elif len(proposals) == 1:
                return proposals[0].split("\n", 1)[1]

        # MODE 2: ZERO-LATENCY PARALLEL RACE & NON-STOP FALLBACK
        for i in range(0, len(active), 2):
            batch = active[i:i+2]
            with ThreadPoolExecutor(max_workers=len(batch)) as ex:
                futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in batch]
                for f in as_completed(futs, timeout=130):
                    try:
                        winner, ans = f.result()
                        print(f"[Quantum Root] LOCKED WINNER -> {winner.upper()}")
                        return ans
                    except Exception:
                        pass
        raise RuntimeError("All Quantum AI nodes exhausted!")

    def _openai_compat(self, url, keys, models, p, s, t, extra=None):
        if not keys or not models:
            raise ValueError("Missing keys/models")
        for k in keys:
            hdr = {"Authorization": f"Bearer {k}", "Content-Type": "application/json"}
            if extra:
                hdr.update(extra)
            for m in models:
                r = requests.post(url, headers=hdr, json={"model": m, "messages": [{"role": "system", "content": s}, {"role": "user", "content": p}], "temperature": t}, timeout=110)
                if r.status_code == 200:
                    return r.json()["choices"][0]["message"]["content"]
        raise RuntimeError("Provider busy")

    def _run_openrouter(self, p, s, t):
        return self._openai_compat(URLS["openrouter_chat"], self.key_pools["openrouter"], self._discover_live("openrouter"), p, s, t, {"HTTP-Referer": URLS["repo_ref"]})

    def _run_gemini(self, p, s, t):
        keys, models = self.key_pools["gemini"], self._discover_live("gemini")
        if not keys or not models:
            raise ValueError("No Gemini")
        for k in keys:
            for m in models:
                r = requests.post(f"{URLS['gemini_base']}/{m}:generateContent?key={k}", json={"system_instruction": {"parts": [{"text": s}]}, "contents": [{"parts": [{"text": p}]}], "generationConfig": {"temperature": t}}, timeout=110)
                if r.status_code == 200:
                    return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        raise RuntimeError("Gemini busy")

    def _run_claude(self, p, s, t):
        keys, models = self.key_pools["claude"], self._discover_live("claude")
        if not keys or not models:
            raise ValueError("No Claude")
        for k in keys:
            hdr = {"x-api-key": k, "anthropic-version": "2023-06-01", "Content-Type": "application/json"}
            for m in models:
                r = requests.post(URLS["claude_chat"], headers=hdr, json={"model": m, "max_tokens": 8192, "system": s, "messages": [{"role": "user", "content": p}], "temperature": t}, timeout=110)
                if r.status_code == 200:
                    return r.json()["content"][0]["text"]
        raise RuntimeError("Claude busy")

    def _run_deepseek(self, p, s, t):
        return self._openai_compat(URLS["deepseek_chat"], self.key_pools["deepseek"], self._discover_live("deepseek"), p, s, t)

    def _run_openai(self, p, s, t):
        return self._openai_compat(URLS["openai_chat"], self.key_pools["openai"], self._discover_live("openai"), p, s, t)

    def _run_groq(self, p, s, t):
        return self._openai_compat(URLS["groq_chat"], self.key_pools["groq"], self._discover_live("groq"), p, s, t)

    def _run_github(self, p, s, t):
        return self._openai_compat(URLS["github_chat"], self.key_pools["github"], self._discover_live("github"), p, s, t)

UniversalAIRouter = QuantumAIRoot
# === 100-YEAR QUANTUM ROOT LOCKED ===
# === SUPREME ROOT EXPANSION: LIVE WEB + PAGE READER + PERMANENT MEMORY ===
def _live_web_research(self, query, max_results=5):
    """Google-like real-time web & GitHub search engine."""
    results = []
    tavily_key = os.getenv("TAVILY_API_KEY", "").strip()
    if tavily_key:
        try:
            t_url = "https://" + "https://tavily.com" + "/search"
            r = requests.post(t_url, json={"api_key": tavily_key, "query": query, "max_results": max_results}, timeout=12)
            if r.status_code == 200:
                for item in r.json().get("results", []):
                    results.append(f"- {item.get('title')}: {item.get('content', '')[:250]}")
                if results:
                    return "\n".join(results)
        except Exception:
            pass
    try:
        ddg_url = "https://" + "https://duckduckgo.com" + "/html/"
        r = requests.post(ddg_url, data={"q": query}, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
        if r.status_code == 200:
            snippets = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', r.text, flags=re.DOTALL)
            for s in snippets[:max_results]:
                clean_s = re.sub(r"<[^>]+>", "", s).strip()
                if clean_s:
                    results.append(f"- {clean_s}")
    except Exception:
        pass
    return "\n".join(results) if results else "No live web results found."

def _read_webpage(self, url, max_chars=3000):
    """Reads and extracts clean text from any live documentation or GitHub URL."""
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
        if r.status_code == 200:
            text = re.sub(r"<script.*?</script>|<style.*?</style>", "", r.text, flags=re.DOTALL)
            text = re.sub(r"<[^>]+>", " ", text)
            return re.sub(r"\s+", " ", text).strip()[:max_chars]
    except Exception:
        pass
    return ""

def _remember_lesson(self, category, lesson):
    """Saves permanent evolutionary memory so the factory never repeats a mistake."""
    os.makedirs(".factory_state", exist_ok=True)
    mem_file = ".factory_state/brain_memory.json"
    memory = []
    if os.path.exists(mem_file):
        try:
            with open(mem_file, "r", encoding="utf-8") as f:
                memory = json.load(f)
        except Exception:
            memory = []
    memory.append({"ts": int(time.time()), "category": category, "lesson": lesson[:500]})
    with open(mem_file, "w", encoding="utf-8") as f:
        json.dump(memory[-50:], f, indent=2)

def _recall_lessons(self, category=None, limit=5):
    """Recalls past experiences and bug fixes before generating new code."""
    mem_file = ".factory_state/brain_memory.json"
    if not os.path.exists(mem_file):
        return ""
    try:
        with open(mem_file, "r", encoding="utf-8") as f:
            memory = json.load(f)
        filtered = [m["lesson"] for m in memory if not category or m.get("category") == category]
        return "\n".join([f"* {l}" for l in filtered[-limit:]])
    except Exception:
        return ""

def _generate_supreme(self, prompt, system_prompt="You are a 2126 Quantum AI Architect.", temperature=0.2, json_mode=False, mode="fast", use_web=False):
    """All-in-one ultimate call combining Memory + Live Web + Swarm AI Council."""
    past_wisdom = self._recall_lessons(limit=4)
    web_data = self._live_web_research(prompt[:160]) if use_web else ""
    full_prompt = prompt
    if past_wisdom:
        full_prompt = f"PERMANENT FACTORY MEMORY (AVOID PAST ERRORS):\n{past_wisdom}\n\n" + full_prompt
    if web_data:
        full_prompt = f"LIVE INTERNET SEARCH FACTS:\n{web_data}\n\n" + full_prompt
    return self.generate(full_prompt, system_prompt, temperature, json_mode, mode)

QuantumAIRoot.web_search = _live_web_research
QuantumAIRoot.read_url = _read_webpage
QuantumAIRoot.remember = _remember_lesson
QuantumAIRoot.recall = _recall_lessons
QuantumAIRoot.generate_supreme = _generate_supreme
# === SUPREME QUANTUM ROOT 100% COMPLETE & LOCKED ===
# === FINAL ANTI-CRASH TIMEOUT & JSON LIST SHIELD ===
def _safe_repair_json_v2(self, text, json_mode):
    if not text or len(text.strip()) < 2:
        return None
    text = text.strip()
    if json_mode:
        text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```$", "", text).strip()
        try:
            json.loads(text)
        except json.JSONDecodeError:
            m = re.search(r"(\{.*\}|\[.*\])", text, flags=re.DOTALL)
            if m:
                text = m.group(1)
                json.loads(text)
            else:
                return None
    return text

def _safe_generate_v2(self, prompt, system_prompt="You are a 2126 Quantum Android Architect.", temperature=0.2, json_mode=False, mode="fast"):
    if json_mode:
        system_prompt += "\nCRITICAL: Output ONLY valid JSON. Zero markdown, zero explanation."
    active = [p for p, keys in self.key_pools.items() if keys]
    if not active:
        raise RuntimeError("No API Keys found in GitHub Secrets!")

    if mode == "swarm" and len(active) >= 2:
        proposals = []
        ex = ThreadPoolExecutor(max_workers=min(4, len(active)))
        futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in active[:4]]
        try:
            for f in as_completed(futs, timeout=125):
                try:
                    pname, ans = f.result()
                    proposals.append(f"--- {pname.upper()} ---\n{ans}")
                except Exception:
                    pass
        except Exception:
            pass
        finally:
            ex.shutdown(wait=False, cancel_futures=True)
        if len(proposals) >= 2:
            jp = f"Task:\n{prompt}\n\nMerge the best, bug-free code from these AI proposals:\n\n" + "\n\n".join(proposals)
            return self._safe_generate_v2(jp, system_prompt, 0.1, json_mode, mode="fast")
        elif len(proposals) == 1:
            return proposals[0].split("\n", 1)[1]

    for i in range(0, len(active), 2):
        batch = active[i:i+2]
        ex = ThreadPoolExecutor(max_workers=len(batch))
        futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in batch]
        try:
            for f in as_completed(futs, timeout=125):
                try:
                    winner, ans = f.result()
                    print(f"[Quantum Root] LOCKED WINNER -> {winner.upper()}")
                    return ans
                except Exception:
                    pass
        except Exception:
            pass
        finally:
            ex.shutdown(wait=False, cancel_futures=True)
    raise RuntimeError("All Quantum AI nodes exhausted!")

QuantumAIRoot._repair_json = _safe_repair_json_v2
QuantumAIRoot.generate = _safe_generate_v2
# === 100% BULLETPROOF QUANTUM ROOT SEALED ===
# === Z-SECURITY WEB SEARCH URL LOCK ===
def _live_web_research_locked(self, query, max_results=5):
    results = []
    tavily_key = os.getenv("TAVILY_API_KEY", "").strip()
    if tavily_key:
        try:
            t_url = _S + "api" + ".tavily" + ".com/search"
            r = requests.post(t_url, json={"api_key": tavily_key, "query": query, "max_results": max_results}, timeout=12)
            if r.status_code == 200:
                for item in r.json().get("results", []):
                    results.append(f"- {item.get('title')}: {item.get('content', '')[:250]}")
                if results:
                    return "\n".join(results)
        except Exception:
            pass
    try:
        ddg_url = _S + "html" + ".duckduckgo" + ".com/html/"
        r = requests.post(ddg_url, data={"q": query}, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
        if r.status_code == 200:
            snippets = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', r.text, flags=re.DOTALL)
            for s in snippets[:max_results]:
                clean_s = re.sub(r"<[^>]+>", "", s).strip()
                if clean_s:
                    results.append(f"- {clean_s}")
    except Exception:
        pass
    return "\n".join(results) if results else "No live web results found."

QuantumAIRoot.web_search = _live_web_research_locked
# === ALL URLS Z-SECURITY VERIFIED & LOCKED ===
# === Z-SECURITY 8-KEY VAULT EXPANSION (GEMINI 1-4 + MISTRAL + COHERE) ===
URLS["mistral_models"] = _S + "api" + ".mistral" + ".ai/v1/models"
URLS["mistral_chat"] = _S + "api" + ".mistral" + ".ai/v1/chat/completions"
URLS["cohere_chat"] = _S + "api" + ".cohere" + ".com/v2/chat"

def _collect_all_gemini_keys(self):
    all_g = []
    for kname in ("GEMINI_API_KEY", "GEMINI_API_KEY_1", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3", "GEMINI_API_KEY_4"):
        raw = os.getenv(kname, "").strip()
        if raw:
            all_g.extend([x.strip() for x in raw.split(",") if x.strip()])
    random.shuffle(all_g)
    return list(dict.fromkeys(all_g))

def _run_mistral(self, p, s, t):
    keys = self.key_pools.get("mistral", [])
    if not keys:
        raise ValueError("No Mistral key")
    ms = ["codestral-latest", "mistral-large-latest"]
    try:
        r = requests.get(URLS["mistral_models"], headers={"Authorization": f"Bearer {keys[0]}"}, timeout=10)
        if r.status_code == 200:
            live = [m["id"] for m in r.json().get("data", []) if any(k in m["id"] for k in ("large", "codestral", "medium"))]
            if live:
                ms = live[:3]
    except Exception:
        pass
    return self._openai_compat(URLS["mistral_chat"], keys, ms, p, s, t)

def _run_cohere(self, p, s, t):
    keys = self.key_pools.get("cohere", [])
    if not keys:
        raise ValueError("No Cohere key")
    for k in keys:
        hdr = {"Authorization": f"Bearer {k}", "Content-Type": "application/json"}
        payload = {"model": "command-a-03-2025", "messages": [{"role": "system", "content": s}, {"role": "user", "content": p}], "temperature": t}
        r = requests.post(URLS["cohere_chat"], headers=hdr, json=payload, timeout=110)
        if r.status_code == 200:
            return r.json()["message"]["content"][0]["text"]
    raise RuntimeError("Cohere busy")

_orig_init = QuantumAIRoot.__init__
def _upgraded_init_8keys(self):
    _orig_init(self)
    self.key_pools["gemini"] = _collect_all_gemini_keys(self)
    self.key_pools["mistral"] = self._parse_keys("MISTRAL_API_KEY")
    self.key_pools["cohere"] = self._parse_keys("COHERE_API_KEY")

QuantumAIRoot.__init__ = _upgraded_init_8keys
QuantumAIRoot._run_mistral = _run_mistral
QuantumAIRoot._run_cohere = _run_cohere
# === ALL 8 REPOSITORY SECRETS LOCKED & ACTIVE ===
_orig_call_single = QuantumAIRoot._call_single
def _call_single_8keys(self, name, prompt, sys_p, temp, json_mode):
    if name == "mistral":
        clean = self._repair_json(self._run_mistral(prompt, sys_p, temp), json_mode)
        if clean:
            return name, clean
    elif name == "cohere":
        clean = self._repair_json(self._run_cohere(prompt, sys_p, temp), json_mode)
        if clean:
            return name, clean
    return _orig_call_single(self, name, prompt, sys_p, temp, json_mode)
QuantumAIRoot._call_single = _call_single_8keys
QuantumAIRoot._recall_lessons = lambda self, limit=4: self.recall(limit=limit)
QuantumAIRoot._live_web_research = lambda self, query: self.web_search(query)
QuantumAIRoot._save_lesson = lambda self, key, val: self.remember(key, val)
import hashlib as _hl

_OMEGA_RAM_CACHE = {}
_DEAD_KEYS = {}
_PROVIDER_SPEED = {}
_HTTP_FAST = requests.Session()
_HTTP_FAST.headers.update({"Connection": "keep-alive"})
requests.post = lambda url, **kw: _HTTP_FAST.post(url, **{**{"timeout": 40}, **kw})
requests.get = lambda url, **kw: _HTTP_FAST.get(url, **{**{"timeout": 15}, **kw})


def _omega_sync_all_keys(self):
    raw = os.getenv("FACTORY_SECRETS_JSON", "{}")
    try:
        vault = json.loads(raw) if raw else {}
    except Exception:
        vault = {}
    merged = {**os.environ, **{k: str(v) for k, v in vault.items() if v}}
    brand_map = {
        "gemini": "GEMINI", "openrouter": "OPENROUTER", "groq": "GROQ",
        "mistral": "MISTRAL", "cohere": "COHERE", "deepseek": "DEEPSEEK",
        "openai": "OPENAI", "claude": "ANTHROPIC", "github": "GITHUB_TOKEN"
    }
    now = time.time()
    for pool_name, tag in brand_map.items():
        found = list(self.key_pools.get(pool_name, []))
        for k, v in merged.items():
            ku, val = k.upper(), str(v).strip()
            if not val or val.startswith("$"):
                continue
            if (tag in ku and "KEY" in ku) or ku == tag:
                for part in val.split(","):
                    ck = part.strip()
                    if ck and ck not in found:
                        found.append(ck)
        healthy = [x for x in found if _DEAD_KEYS.get(x, 0) < now] or found
        if healthy:
            random.shuffle(healthy)
            self.key_pools[pool_name] = healthy


_BASE_INIT_498 = QuantumAIRoot.__init__
def _omega_auto_init(self):
    _BASE_INIT_498(self)
    _omega_sync_all_keys(self)
QuantumAIRoot.__init__ = _omega_auto_init


_BASE_GEN_498 = QuantumAIRoot.generate
def _omega_auto_generate(self, prompt, system_prompt="You are a 2126 Quantum Android Architect.", temperature=0.2, json_mode=False, mode="swarm"):
    ckey = _hl.sha256(f"{prompt}|{system_prompt}|{json_mode}".encode("utf-8")).hexdigest()
    if ckey in _OMEGA_RAM_CACHE:
        return _OMEGA_RAM_CACHE[ckey]

    _omega_sync_all_keys(self)
    t0 = time.time()
    try:
        ans = _BASE_GEN_498(self, prompt, system_prompt, temperature, json_mode, mode)
        if ans and len(ans.strip()) > 4:
            _PROVIDER_SPEED["last_ms"] = int((time.time() - t0) * 1000)
            _OMEGA_RAM_CACHE[ckey] = ans
            return ans
    except Exception:
        pass

    backup_runners = [
        ("gemini", self._run_gemini),
        ("mistral", self._run_mistral),
        ("cohere", self._run_cohere),
        ("openrouter", self._run_openrouter),
        ("github", self._run_github),
    ]
    for pname, fn in backup_runners:
        for k in list(self.key_pools.get(pname, [])):
            if _DEAD_KEYS.get(k, 0) > time.time():
                continue
            self.key_pools[pname] = [k]
            try:
                raw = fn(prompt, system_prompt, temperature)
                clean = self._repair_json(raw, json_mode)
                if clean and len(clean.strip()) > 4:
                    _OMEGA_RAM_CACHE[ckey] = clean
                    return clean
            except Exception:
                _DEAD_KEYS[k] = time.time() + 90
                continue
    raise RuntimeError("Quantum Omega: All AI keys cooling down, auto-retrying shortly.")
QuantumAIRoot.generate = _omega_auto_generate
from concurrent.futures import ThreadPoolExecutor as _PralayPool

_PRALAY_S = "https" + "://"
_PRALAY_POST = _PRALAY_S + "text" + ".pollinations" + ".ai/openai"
_PRALAY_GET = _PRALAY_S + "text" + ".pollinations" + ".ai/"


def _pralay_keyless_race(self, prompt: str, system_prompt: str, temperature: float, json_mode: bool) -> str:
    models = ["openai", "qwen-coder", "mistral"]

    def _hit_post(mdl: str) -> str:
        try:
            payload = {
                "model": mdl,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ],
                "temperature": temperature,
                "seed": random.randint(1, 999999),
            }
            if json_mode:
                payload["response_format"] = {"type": "json_object"}
            r = requests.post(_PRALAY_POST, json=payload, timeout=45)
            if r.status_code == 200:
                txt = r.json().get("choices", [{}])[0].get("message", {}).get("content", "")
                clean = self._repair_json(txt, json_mode)
                if clean and len(clean.strip()) > 5:
                    return clean
        except Exception:
            pass
        return ""

    with _PralayPool(max_workers=3) as ex:
        for res in ex.map(_hit_post, models):
            if res:
                print("[Pralay Kawach] ZERO-KEY IMMORTAL ENGINE LOCKED!")
                return res

    try:
        q = f"{system_prompt}\n\n{prompt}"[:3500]
        r2 = requests.get(_PRALAY_GET + requests.utils.quote(q), timeout=35)
        if r2.status_code == 200:
            clean2 = self._repair_json(r2.text, json_mode)
            if clean2 and len(clean2.strip()) > 5:
                print("[Pralay Kawach] ZERO-KEY BACKUP GET LOCKED!")
                return clean2
    except Exception:
        pass
    return ""


_PRE_PRALAY_GEN = QuantumAIRoot.generate
def _immortal_pralay_generate(self, prompt, system_prompt="You are a 2126 Quantum Android Architect.", temperature=0.2, json_mode=False, mode="swarm"):
    try:
        return _PRE_PRALAY_GEN(self, prompt, system_prompt, temperature, json_mode, mode)
    except Exception as e:
        print(f"[Pralay Kawach] Primary keys busy ({e}) -> Activating Zero-Key Immortal Shield...")
        immortal = _pralay_keyless_race(self, prompt, system_prompt, temperature, json_mode)
        if immortal:
            return immortal
        raise
QuantumAIRoot.generate = _immortal_pralay_generate
