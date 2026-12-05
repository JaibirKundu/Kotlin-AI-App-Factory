import os
import re
import json
import time
import random
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

# --- 100-YEAR LOCKED ENDPOINT MATRIX (ANTI-TRUNCATION) ---
URLS = {
    "openrouter_models": "https://" + "openrouter.ai" + "/api/v1/models",
    "openrouter_chat": "https://" + "openrouter.ai" + "/api/v1/chat/completions",
    "gemini_base": "https://" + "https://googleapis.com" + "/v1beta/models",
    "openai_models": "https://" + "https://openai.com" + "/v1/models",
    "openai_chat": "https://" + "https://openai.com" + "/v1/chat/completions",
    "claude_models": "https://" + "https://anthropic.com" + "/v1/models",
    "claude_chat": "https://" + "https://anthropic.com" + "/v1/messages",
    "deepseek_models": "https://" + "https://deepseek.com" + "/models",
    "deepseek_chat": "https://" + "https://deepseek.com" + "/chat/completions",
    "groq_models": "https://" + "https://groq.com" + "/openai/v1/models",
    "groq_chat": "https://" + "https://groq.com" + "/openai/v1/chat/completions",
    "github_models": "https://" + "https://azure.com" + "/models",
    "github_chat": "https://" + "https://azure.com" + "/chat/completions",
    "repo_ref": "https://" + "https://github.com" + "/Kotlin-AI-App-Factory"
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
