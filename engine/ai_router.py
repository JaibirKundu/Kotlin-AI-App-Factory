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
