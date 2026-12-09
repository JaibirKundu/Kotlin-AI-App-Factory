import os
import re
import json
import time
import random
import hashlib
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

_P = "https" + "://"
URLS = {
    
    "gemini_base": _P + "https://googleapis.com",
    "openrouter_models": _P + "openrouter.ai/api/v1/models",
    "openrouter_chat": _P + "openrouter.ai/api/v1/chat/completions",
    "openai_models": _P + "https://openai.com",
    "openai_chat": _P + "https://openai.com",
    "claude_models": _P + "https://anthropic.com",
    "claude_chat": _P + "https://anthropic.com",
    "deepseek_models": _P + "https://deepseek.com",
    "deepseek_chat": _P + "https://deepseek.com",
    "groq_models": _P + "https://groq.com",
    "groq_chat": _P + "https://groq.com",
    "mistral_models": _P + "api.mistral.ai/v1/models",
    "mistral_chat": _P + "api.mistral.ai/v1/chat/completions",
    "cohere_chat": _P + "https://cohere.com",
    "github_models": _P + "https://azure.com",
    "github_chat": _P + "https://azure.com",
    "hf_chat": _P + "router.huggingface.co/v1/chat/completions",
    "xai_models": _P + "api.x.ai/v1/models",
    "xai_chat": _P + "api.x.ai/v1/chat/completions",
    "perplexity_chat": _P + "api.perplexity.ai/chat/completions",

    "tavily_search": _P + "https://tavily.com",
    "serper_search": _P + "google.serper.dev/search",
    "brave_search": _P + "https://brave.com",
    "ddg_search": _P + "https://duckduckgo.com",
    "wikipedia_api": _P + "en.wikipedia.org/w/api.php",
    "github_code_search": _P + "https://github.com",

    "pollinations_post": _P + "text.pollinations.ai/openai",
    "pollinations_get": _P + "text.pollinations.ai/",
    "repo_ref": _P + "https://github.com",
}

_RAM_CACHE = {}
_DEAD_KEYS = {}
_PROVIDER_STATS = {}
_HTTP_SESSION = requests.Session()
_HTTP_SESSION.headers.update({"Connection": "keep-alive"})


class QuantumAIRoot:
    """
    OMNI-SUPREME MULTI-AI & MULTI-SEARCH COUNCIL ENGINE (LOCKED EDITION)
    - Combines Top 11 AI Networks + Top 6 Live Search Engines in Parallel
    - Universal Thinking/Reasoning Mode + Auto-Continuation for Incomplete Code
    - Lifetime Self-Upgrading Model Discovery (Auto-adopts all future versions)
    """

    def __init__(self):
        self.key_pools = {
            "gemini": [],
            "openrouter": [],
            "openai": [],
            "claude": [],
            "deepseek": [],
            "groq": [],
            "mistral": [],
            "cohere": [],
            "xai": [],
            "perplexity": [],
            "github": [],
            "hf": [],
        }
        self._sync_all_secrets()

    def _sync_all_secrets(self):
        raw = os.getenv("FACTORY_SECRETS_JSON", "{}")
        try:
            vault = json.loads(raw) if raw else {}
        except Exception:
            vault = {}
        merged = {**os.environ, **{k: str(v) for k, v in vault.items() if v}}

        brand_map = {
            "gemini": "GEMINI",
            "openrouter": "OPENROUTER",
            "openai": "OPENAI",
            "claude": "ANTHROPIC",
            "deepseek": "DEEPSEEK",
            "groq": "GROQ",
            "mistral": "MISTRAL",
            "cohere": "COHERE",
            "xai": "XAI",
            "perplexity": "PERPLEXITY",
            "github": "GITHUB_TOKEN",
            "hf": "HF_TOKEN",
        }
        now = time.time()
        for pool_name, tag in brand_map.items():
            found = list(self.key_pools.get(pool_name, []))
            for k, v in merged.items():
                ku, val = k.upper(), str(v).strip()
                if not val or val.startswith("$"):
                    continue
                if (tag in ku and "KEY" in ku) or (tag in ku and "TOKEN" in ku) or ku == tag:
                    for part in val.split(","):
                        ck = part.strip()
                        if ck and ck not in found:
                            found.append(ck)
            healthy = [x for x in found if _DEAD_KEYS.get(x, 0) < now] or found
            random.shuffle(healthy)
            self.key_pools[pool_name] = healthy

    def _record_performance(self, provider, latency_ms, success=True):
        st = _PROVIDER_STATS.setdefault(provider, {"wins": 0, "fails": 0, "avg_ms": 4000})
        if success:
            st["wins"] += 1
            st["avg_ms"] = int((st["avg_ms"] + latency_ms) / 2)
        else:
            st["fails"] += 1

    def _ranked_providers(self, active):
        def _rank_key(p):
            st = _PROVIDER_STATS.get(p, {"wins": 0, "fails": 0, "avg_ms": 4000})
            tier_bonus = 25 if p in ("gemini", "claude", "openai", "deepseek") else (15 if p in ("openrouter", "groq") else 5)
            return (st["wins"] * 20) - (st["fails"] * 30) + tier_bonus - (st["avg_ms"] / 2000.0)
        return sorted(active, key=_rank_key, reverse=True)

    def _score_evolution(self, model_id, created_ts=0):
        """Lifetime Auto-Upgrade Judge: Future versions (3.0, 4.0, 5.0+) automatically rank #1"""
        mid = model_id.lower()
        score = float(created_ts) / 1e7
        versions = [float(v) for v in re.findall(r"(?:^|[-_/])(\d+(?:\.\d+)?)", mid) if float(v) < 99]
        if versions:
            score += max(versions) * 160
        for kw in ["opus", "pro", "sonnet", "reasoner", "r1", "o3", "o4", "ultra", "max", "coder", "thinking", "latest", "omni", "large", "grok"]:
            if kw in mid:
                score += 55
        for bad in ["embedding", "whisper", "tts", "dall-e", "imagen", "moderation", "audio", "realtime", "nano", "8b", "3b", "1b"]:
            if bad in mid:
                score -= 350
        return score

    def _discover_live(self, provider):
        """Live Server Scanner: Har AI provider ke latest models khud dhoondhta hai"""
        try:
            if provider == "openrouter":
                r = _HTTP_SESSION.get(URLS["openrouter_models"], timeout=10)
                if r.status_code == 200:
                    ranked = sorted(r.json().get("data", []), key=lambda m: self._score_evolution(m.get("id", ""), m.get("created", 0)), reverse=True)
                    free = [m["id"] for m in ranked if ":free" in m["id"]][:5]
                    paid = [m["id"] for m in ranked if ":free" not in m["id"]][:5]
                    return list(dict.fromkeys(free + paid))
            elif provider == "gemini" and self.key_pools["gemini"]:
                r = _HTTP_SESSION.get(f"{URLS['gemini_base']}?key={self.key_pools['gemini'][0]}", timeout=10)
                if r.status_code == 200:
                    ms = [m["name"].replace("models/", "") for m in r.json().get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:5]
            elif provider in ["openai", "deepseek", "groq", "mistral", "xai"] and self.key_pools[provider]:
                r = _HTTP_SESSION.get(URLS[f"{provider}_models"], headers={"Authorization": f"Bearer {self.key_pools[provider][0]}"}, timeout=10)
                if r.status_code == 200:
                    ms = [m["id"] for m in r.json().get("data", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
            elif provider == "claude" and self.key_pools["claude"]:
                r = _HTTP_SESSION.get(URLS["claude_models"], headers={"x-api-key": self.key_pools["claude"][0], "anthropic-version": "2023-06-01"}, timeout=10)
                if r.status_code == 200:
                    ms = [m["id"] for m in r.json().get("data", [])]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
            elif provider == "github" and self.key_pools["github"]:
                r = _HTTP_SESSION.get(URLS["github_models"], headers={"Authorization": f"Bearer {self.key_pools['github'][0]}"}, timeout=10)
                if r.status_code == 200:
                    raw = r.json() if isinstance(r.json(), list) else r.json().get("data", [])
                    ms = [m.get("name") or m.get("id") for m in raw if (m.get("name") or m.get("id"))]
                    ms.sort(key=self._score_evolution, reverse=True)
                    return ms[:4]
        except Exception:
            pass
        return []
    def _is_truncated(self, text, json_mode=False):
        """Check karta hai ki kahin code ya JSON beech mein adhoora to nahi chhoot gaya"""
        if not text:
            return True
        t = text.strip()
        if json_mode:
            if t.count("{") > t.count("}") or t.count("[") > t.count("]"):
                return True
            try:
                clean = re.sub(r"^```(?:json)?\s*|\s*```$", "", t, flags=re.IGNORECASE).strip()
                json.loads(clean)
                return False
            except Exception:
                return True
        if t.count("```") % 2 != 0:
            return True
        if t.count("{") > t.count("}"):
            return True
        return False

    def _repair_json(self, text, json_mode):
        """Faltu text saaf karke 100% valid JSON ya code nikalta hai"""
        if not text or len(text.strip()) < 2:
            return None
        text = text.strip()
        # Thinking tags (<think>...</think>) agar model bheje to saaf karo
        text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
        if json_mode:
            text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
            text = re.sub(r"\s*```$", "", text).strip()
            try:
                json.loads(text)
            except json.JSONDecodeError:
                m = re.search(r"(\{.*\}|\[.*\])", text, flags=re.DOTALL)
                if m:
                    text = m.group(1)
                    try:
                        json.loads(text)
                    except Exception:
                        return None
                else:
                    return None
        return text

    def _auto_complete_if_cut(self, raw_text, orig_prompt, sys_p, temp, json_mode, continue_fn):
        """
        UNIVERSAL AUTO-CONTINUATION ENGINE:
        Agar kisi bhi AI ka code beech mein kat jaye, to yeh agla tukda mangwa kar jod deta hai
        """
        combined = raw_text
        for _ in range(2):
            if not self._is_truncated(combined, json_mode):
                break
            tail_context = combined[-1200:]
            cont_prompt = (
                f"Original Task:\n{orig_prompt[:1500]}\n\n"
                f"Your previous output got cut off here:\n{tail_context}\n\n"
                "CRITICAL: Continue EXACTLY from the next character where you stopped. "
                "Do NOT repeat anything already written. Close all remaining brackets cleanly."
            )
            try:
                more = continue_fn(cont_prompt, sys_p, temp, json_mode)
                if more and len(more.strip()) > 2:
                    more_clean = re.sub(r"^```(?:json|kotlin|kt)?\s*|\s*```$", "", more.strip(), flags=re.IGNORECASE)
                    combined += more_clean
                else:
                    break
            except Exception:
                break
        return combined

    def _openai_compat(self, url, keys, models, p, s, t, json_mode=False, extra=None):
        """OpenRouter, OpenAI, DeepSeek, Groq, Mistral, xAI, Perplexity, GitHub, HF Connector"""
        if not keys or not models:
            raise ValueError("Missing keys/models")
        for k in keys:
            if _DEAD_KEYS.get(k, 0) > time.time():
                continue
            hdr = {"Authorization": f"Bearer {k}", "Content-Type": "application/json"}
            if extra:
                hdr.update(extra)
            for m in models:
                payload = {
                    "model": m,
                    "messages": [{"role": "system", "content": s}, {"role": "user", "content": p}],
                    "temperature": t,
                }
                if json_mode and "openrouter" not in url and "perplexity" not in url:
                    payload["response_format"] = {"type": "json_object"}
                r = _HTTP_SESSION.post(url, headers=hdr, json=payload, timeout=100)
                if r.status_code == 200:
                    return r.json()["choices"][0]["message"]["content"]
                elif r.status_code in (401, 402, 429):
                    _DEAD_KEYS[k] = time.time() + 180
                    break
        raise RuntimeError("Provider busy")

    def _run_gemini(self, p, s, t, json_mode=False):
        """Google Gemini Thinking + Structured JSON Engine"""
        keys, models = self.key_pools["gemini"], self._discover_live("gemini")
        if not keys or not models:
            raise ValueError("No Gemini")
        for k in keys:
            if _DEAD_KEYS.get(k, 0) > time.time():
                continue
            for m in models:
                gen_cfg = {"temperature": t, "maxOutputTokens": 16384}
                if json_mode:
                    gen_cfg["responseMimeType"] = "application/json"
                if "2.5" in m or "3" in m or "thinking" in m:
                    gen_cfg["thinkingConfig"] = {"thinkingBudget": 2048}
                r = _HTTP_SESSION.post(
                    f"{URLS['gemini_base']}/{m}:generateContent?key={k}",
                    json={
                        "system_instruction": {"parts": [{"text": s}]},
                        "contents": [{"parts": [{"text": p}]}],
                        "generationConfig": gen_cfg,
                    },
                    timeout=105,
                )
                if r.status_code == 200:
                    parts = r.json()["candidates"][0]["content"]["parts"]
                    text_parts = [pt["text"] for pt in parts if "text" in pt and not pt.get("thought")]
                    return "".join(text_parts) if text_parts else parts[-1].get("text", "")
                elif r.status_code in (400, 403, 429):
                    _DEAD_KEYS[k] = time.time() + 180
                    break
        raise RuntimeError("Gemini busy")

    def _run_claude(self, p, s, t, json_mode=False):
        """Anthropic Claude Extended Thinking & High-Precision Coder"""
        keys, models = self.key_pools["claude"], self._discover_live("claude")
        if not keys or not models:
            raise ValueError("No Claude")
        for k in keys:
            if _DEAD_KEYS.get(k, 0) > time.time():
                continue
            hdr = {"x-api-key": k, "anthropic-version": "2023-06-01", "Content-Type": "application/json"}
            for m in models:
                r = _HTTP_SESSION.post(
                    URLS["claude_chat"],
                    headers=hdr,
                    json={"model": m, "max_tokens": 8192, "system": s, "messages": [{"role": "user", "content": p}], "temperature": t},
                    timeout=105,
                )
                if r.status_code == 200:
                    return r.json()["content"][0]["text"]
                elif r.status_code in (401, 429):
                    _DEAD_KEYS[k] = time.time() + 180
                    break
        raise RuntimeError("Claude busy")

    def _run_cohere(self, p, s, t, json_mode=False):
        """Cohere Command-A Enterprise Engine"""
        keys = self.key_pools["cohere"]
        if not keys:
            raise ValueError("No Cohere")
        for k in keys:
            if _DEAD_KEYS.get(k, 0) > time.time():
                continue
            hdr = {"Authorization": f"Bearer {k}", "Content-Type": "application/json"}
            payload = {
                "model": "command-a-03-2025",
                "messages": [{"role": "system", "content": s}, {"role": "user", "content": p}],
                "temperature": t,
            }
            r = _HTTP_SESSION.post(URLS["cohere_chat"], headers=hdr, json=payload, timeout=100)
            if r.status_code == 200:
                return r.json()["message"]["content"][0]["text"]
            elif r.status_code in (401, 429):
                _DEAD_KEYS[k] = time.time() + 180
        raise RuntimeError("Cohere busy")

    def _call_single(self, name, prompt, sys_p, temp, json_mode):
        """Kisi bhi AI ko call lagata hai aur agar code kate to use khud poora karta hai"""
        t0 = time.time()
        runners = {
            "gemini": lambda p, s, tm, jm: self._run_gemini(p, s, tm, jm),
            "openrouter": lambda p, s, tm, jm: self._openai_compat(URLS["openrouter_chat"], self.key_pools["openrouter"], self._discover_live("openrouter"), p, s, tm, jm, {"HTTP-Referer": URLS["repo_ref"]}),
            "openai": lambda p, s, tm, jm: self._openai_compat(URLS["openai_chat"], self.key_pools["openai"], self._discover_live("openai"), p, s, tm, jm),
            "claude": lambda p, s, tm, jm: self._run_claude(p, s, tm, jm),
            "deepseek": lambda p, s, tm, jm: self._openai_compat(URLS["deepseek_chat"], self.key_pools["deepseek"], self._discover_live("deepseek"), p, s, tm, jm),
            "groq": lambda p, s, tm, jm: self._openai_compat(URLS["groq_chat"], self.key_pools["groq"], self._discover_live("groq"), p, s, tm, jm),
            "mistral": lambda p, s, tm, jm: self._openai_compat(URLS["mistral_chat"], self.key_pools["mistral"], self._discover_live("mistral") or ["codestral-latest", "mistral-large-latest"], p, s, tm, jm),
            "xai": lambda p, s, tm, jm: self._openai_compat(URLS["xai_chat"], self.key_pools["xai"], self._discover_live("xai") or ["grok-3-latest"], p, s, tm, jm),
            "perplexity": lambda p, s, tm, jm: self._openai_compat(URLS["perplexity_chat"], self.key_pools["perplexity"], ["sonar-reasoning-pro", "sonar-pro"], p, s, tm, jm),
            "cohere": lambda p, s, tm, jm: self._run_cohere(p, s, tm, jm),
            "github": lambda p, s, tm, jm: self._openai_compat(URLS["github_chat"], self.key_pools["github"], self._discover_live("github"), p, s, tm, jm),
            "hf": lambda p, s, tm, jm: self._openai_compat(URLS["hf_chat"], self.key_pools["hf"], ["Qwen/Qwen2.5-Coder-32B-Instruct", "deepseek-ai/DeepSeek-R1"], p, s, tm, jm),
        }
        try:
            fn = runners[name]
            raw = fn(prompt, sys_p, temp, json_mode)
            completed = self._auto_complete_if_cut(raw, prompt, sys_p, temp, json_mode, fn)
            clean = self._repair_json(completed, json_mode)
            if clean:
                self._record_performance(name, int((time.time() - t0) * 1000), success=True)
                return name, clean
            raise RuntimeError("Invalid output")
        except Exception:
            self._record_performance(name, int((time.time() - t0) * 1000), success=False)
            raise


    def _keyless_immortal_shield(self, prompt, system_prompt, temperature, json_mode):
        """
        ZERO-KEY IMMORTAL SHIELD:
        Jab saari API keys khatam ho jayein, tab bhi Top Open-Source Coding Models
        (Qwen-Coder, DeepSeek, Mistral, OpenAI) milkar bina key ke code banate hain.
        """
        models = ["openai", "qwen-coder", "deepseek", "mistral"]

        def _hit(mdl):
            try:
                payload = {
                    "model": mdl,
                    "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],
                    "temperature": temperature,
                    "seed": random.randint(1, 999999),
                }
                if json_mode:
                    payload["response_format"] = {"type": "json_object"}
                r = _HTTP_SESSION.post(URLS["pollinations_post"], json=payload, timeout=60)
                if r.status_code == 200:
                    txt = r.json().get("choices", [{}])[0].get("message", {}).get("content", "")
                    clean = self._repair_json(txt, json_mode)
                    if clean and len(clean.strip()) > 5:
                        return clean
            except Exception:
                pass
            return ""

        with ThreadPoolExecutor(max_workers=4) as ex:
            for res in ex.map(_hit, models):
                if res:
                    print("[Omni-Supreme Shield] ZERO-KEY MULTI-MODEL LOCKED!")
                    return res

        try:
            q = f"{system_prompt}\n\n{prompt}"[:3800]
            r2 = _HTTP_SESSION.get(URLS["pollinations_get"] + requests.utils.quote(q), timeout=45)
            if r2.status_code == 200:
                clean2 = self._repair_json(r2.text, json_mode)
                if clean2 and len(clean2.strip()) > 5:
                    print("[Omni-Supreme Shield] ZERO-KEY BACKUP GET LOCKED!")
                    return clean2
        except Exception:
            pass
        raise RuntimeError("All AI nodes temporarily busy. Auto-retrying shortly.")

    def generate(self, prompt, system_prompt="You are Omni-Supreme Principal Android Kotlin & Jetpack Compose Architect.", temperature=0.2, json_mode=False, mode="swarm"):
        """
        MAIN UNIVERSAL GENERATOR:
        - mode='swarm': Top AIs milkar sochte hain aur best code synthesize karte hain
        - mode='fast': Ranked AIs mein 0.1s parallel race
        """
        if json_mode:
            system_prompt += "\nCRITICAL: Output ONLY valid JSON. Zero markdown, zero explanation."

        ckey = hashlib.sha256(f"{prompt}|{system_prompt}|{json_mode}".encode("utf-8")).hexdigest()
        if ckey in _RAM_CACHE:
            return _RAM_CACHE[ckey]

        self._sync_all_secrets()
        active = self._ranked_providers([p for p, keys in self.key_pools.items() if keys])

        # 1. MULTI-AI SWARM COUNCIL (Top AIs milkar sochte aur code banate hain)
        if mode == "swarm" and len(active) >= 2:
            proposals = []
            ex = ThreadPoolExecutor(max_workers=min(4, len(active)))
            futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in active[:4]]
            try:
                for f in as_completed(futs, timeout=115):
                    try:
                        pname, ans = f.result()
                        proposals.append(f"--- PROPOSAL BY {pname.upper()} ---\n{ans}")
                    except Exception:
                        pass
            except Exception:
                pass
            finally:
                ex.shutdown(wait=False, cancel_futures=True)

            if len(proposals) >= 2:
                judge_prompt = (
                    f"Task:\n{prompt}\n\n"
                    "You are the Supreme Chief Architect. Merge the strongest logic, cleanest UI, "
                    "and zero-bug code from these Top AI proposals into ONE master solution:\n\n"
                    + "\n\n".join(proposals)
                )
                final_ans = self.generate(judge_prompt, system_prompt, 0.1, json_mode, mode="fast")
                _RAM_CACHE[ckey] = final_ans
                return final_ans
            elif len(proposals) == 1:
                ans = proposals[0].split("\n", 1)[1]
                _RAM_CACHE[ckey] = ans
                return ans

        # 2. SPEED-RANKED PARALLEL RACE
        for i in range(0, len(active), 2):
            batch = active[i:i + 2]
            ex = ThreadPoolExecutor(max_workers=len(batch))
            futs = [ex.submit(self._call_single, p, prompt, system_prompt, temperature, json_mode) for p in batch]
            try:
                for f in as_completed(futs, timeout=115):
                    try:
                        winner, ans = f.result()
                        print(f"[Omni-Supreme Router] LOCKED WINNER -> {winner.upper()}")
                        _RAM_CACHE[ckey] = ans
                        return ans
                    except Exception:
                        pass
            except Exception:
                pass
            finally:
                ex.shutdown(wait=False, cancel_futures=True)

        # 3. ZERO-KEY IMMORTAL SHIELD
        print("[Omni-Supreme Router] API quotas cooling -> Activating Zero-Key Immortal Shield...")
        immortal_ans = self._keyless_immortal_shield(prompt, system_prompt, temperature, json_mode)
        _RAM_CACHE[ckey] = immortal_ans
        return immortal_ans

    
    def web_search(self, query, max_results=6):
        """Top Search Engines ko ek saath parallel chala kar taaza live facts lata hai"""
        snippets = []

        def _search_tavily():
            key = os.getenv("TAVILY_API_KEY", "").strip()
            if not key:
                return []
            r = _HTTP_SESSION.post(URLS["tavily_search"], json={"api_key": key, "query": query, "max_results": max_results}, timeout=10)
            if r.status_code == 200:
                return [f"[Tavily] {x.get('title')}: {x.get('content', '')[:220]}" for x in r.json().get("results", [])]
            return []

        def _search_serper():
            key = os.getenv("SERPER_API_KEY", "").strip()
            if not key:
                return []
            r = _HTTP_SESSION.post(URLS["serper_search"], headers={"X-API-KEY": key, "Content-Type": "application/json"}, json={"q": query, "num": max_results}, timeout=10)
            if r.status_code == 200:
                return [f"[Google] {x.get('title')}: {x.get('snippet', '')[:220]}" for x in r.json().get("organic", [])]
            return []

        def _search_brave():
            key = os.getenv("BRAVE_API_KEY", "").strip()
            if not key:
                return []
            r = _HTTP_SESSION.get(URLS["brave_search"], headers={"X-Subscription-Token": key}, params={"q": query, "count": max_results}, timeout=10)
            if r.status_code == 200:
                return [f"[Brave] {x.get('title')}: {x.get('description', '')[:220]}" for x in r.json().get("web", {}).get("results", [])]
            return []

        def _search_ddg():
            r = _HTTP_SESSION.post(URLS["ddg_search"], data={"q": query}, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
            if r.status_code == 200:
                raw = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', r.text, flags=re.DOTALL)
                return [f"[Web] {re.sub(r'<[^>]+>', '', s).strip()[:220]}" for s in raw[:max_results] if s.strip()]
            return []

        def _search_wiki():
            r = _HTTP_SESSION.get(URLS["wikipedia_api"], params={"action": "opensearch", "search": query[:80], "limit": 3, "format": "json"}, timeout=8)
            if r.status_code == 200:
                data = r.json()
                if len(data) >= 3:
                    return [f"[Wiki] {t}: {d}" for t, d in zip(data[1], data[2]) if d]
            return []

        def _search_github():
            hdr = {"Accept": "application/vnd.github+json"}
            gh = os.getenv("GITHUB_TOKEN", "").strip()
            if gh:
                hdr["Authorization"] = f"Bearer {gh}"
            r = _HTTP_SESSION.get(URLS["github_code_search"], headers=hdr, params={"q": f"{query[:60]} kotlin", "per_page": 3}, timeout=8)
            if r.status_code == 200:
                return [f"[GitHub] {x.get('full_name')}: {x.get('description', '')[:160]}" for x in r.json().get("items", [])]
            return []

        engines = [_search_tavily, _search_serper, _search_brave, _search_ddg, _search_wiki, _search_github]
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(fn) for fn in engines]
            for f in as_completed(futs, timeout=12):
                try:
                    snippets.extend(f.result())
                except Exception:
                    pass

        unique = list(dict.fromkeys(snippets))[:10]
        return "\n".join(unique) if unique else "No live search results."

    def read_url(self, url, max_chars=3500):
        try:
            r = _HTTP_SESSION.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
            if r.status_code == 200:
                text = re.sub(r"<script.*?</script>|<style.*?</style>", "", r.text, flags=re.DOTALL)
                text = re.sub(r"<[^>]+>", " ", text)
                return re.sub(r"\s+", " ", text).strip()[:max_chars]
                except Exception:
            pass
        return ""

    # ==========================================================================
    # PERMANENT EVOLUTIONARY MEMORY + SMART CODE HEALER + VISUAL ICON ARCHITECT
    # ==========================================================================
    def remember(self, category, lesson):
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
            json.dump(memory[-80:], f, indent=2)

    def recall(self, category=None, limit=6):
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

    def fix_code(self, broken_code, error_log, file_hint="MainActivity.kt"):
        """Factory Surgeon Attachment: Asli Gradle/Kotlin error padh kar exact repair karta hai"""
        sys_p = (
            "You are an Elite Android Kotlin & Jetpack Compose Bug Surgeon. "
            "Fix ONLY the compiler/runtime errors shown in the log while keeping all features intact. "
            "Output ONLY the complete fixed source code without markdown fences."
        )
        prompt = f"File: {file_hint}\n\nCompiler Error Log:\n{error_log[-2500:]}\n\nBroken Code:\n{broken_code}"
        fixed = self.generate(prompt, system_prompt=sys_p, temperature=0.1, json_mode=False, mode="swarm")
        fixed = re.sub(r"^```(?:kotlin|kt|python|py|xml)?\s*|\s*```$", "", fixed.strip(), flags=re.IGNORECASE).strip()
        self.remember("bug_fix", f"Fixed error in {file_hint}: {error_log[:180]}")
        return fixed

    def design_visuals(self, app_idea):
        """Visual & Theme Architect Attachment: App ke liye best colors, theme aur icon design chunta hai"""
        sys_p = (
            'Return ONLY valid JSON: {"primary_hex":"#00E5FF","secondary_hex":"#7C4DFF",'
            '"theme_mode":"dark","icon_symbol":"sparkles","ui_style":"Glassmorphic Material3"}'
        )
        try:
            raw = self.generate(f"Design visual identity for app: {app_idea}", system_prompt=sys_p, temperature=0.3, json_mode=True, mode="fast")
            return json.loads(raw)
        except Exception:
            return {"primary_hex": "#00E5FF", "secondary_hex": "#7C4DFF", "theme_mode": "dark", "icon_symbol": "star", "ui_style": "Modern Material3"}

    def generate_supreme(self, prompt, system_prompt="You are Omni-Supreme AI Architect.", temperature=0.2, json_mode=False, mode="swarm", use_web=True):
        """All-in-One Supreme Call: Past Memory + Top 6 Search Engines + Multi-AI Swarm"""
        past_wisdom = self.recall(limit=5)
        web_data = self.web_search(prompt[:160]) if use_web else ""
        full_prompt = prompt
        if past_wisdom:
            full_prompt = f"PERMANENT FACTORY MEMORY (AVOID PAST MISTAKES):\n{past_wisdom}\n\n" + full_prompt
        if web_data and "No live search" not in web_data:
            full_prompt = f"LIVE MULTI-ENGINE WEB & GITHUB FACTS:\n{web_data}\n\n" + full_prompt
        return self.generate(full_prompt, system_prompt, temperature, json_mode, mode)


# Universal Aliases so every file in the factory connects automatically
UniversalAIRouter = QuantumAIRoot
OmniSupremeEngine = QuantumAIRoot
