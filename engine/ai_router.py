import os
import json
import time
import requests

class UniversalAIRouter:
    """
    24x7 Non-Stop & Self-Evolving AI Router
    Connects OpenRouter, Gemini, Claude, DeepSeek, and GPT with automatic fallback
    and live discovery of the latest coding models.
    """
    def __init__(self):
        self.keys = {
            "openrouter": os.getenv("OPENROUTER_API_KEY", "").strip(),
            "gemini": os.getenv("GEMINI_API_KEY", "").strip(),
            "deepseek": os.getenv("DEEPSEEK_API_KEY", "").strip(),
            "openai": os.getenv("OPENAI_API_KEY", "").strip(),
            "claude": os.getenv("ANTHROPIC_API_KEY", "").strip(),
            "github": os.getenv("GITHUB_TOKEN", "").strip()
        }
        self.latest_models = self._discover_latest_models()

    def _discover_latest_models(self):
        """Dynamically fetches the newest top-tier coding models from OpenRouter."""
        default_models = [
            "anthropic/claude-3.7-sonnet",
            "google/gemini-2.5-pro-exp-03-25:free",
            "deepseek/deepseek-r1",
            "openai/gpt-4o"
        ]
        try:
            resp = requests.get("https://openrouter.ai", timeout=10)
            if resp.status_code == 200:
                data = resp.json().get("data", [])
                # Prioritize newest flagship coding models from top labs
                priority_keywords = ["claude", "gemini", "deepseek", "gpt", "qwen"]
                discovered = []
                for kw in priority_keywords:
                    matches = [m["id"] for m in data if kw in m["id"].lower() and ("pro" in m["id"].lower() or "sonnet" in m["id"].lower() or "r1" in m["id"].lower() or "4o" in m["id"].lower())]
                    if matches:
                        discovered.append(matches[0])
                return discovered if discovered else default_models
        except Exception:
            pass
        return default_models

    def generate(self, prompt, system_prompt="You are an expert Android Kotlin & Jetpack Compose architect.", temperature=0.2):
        """Tries all configured AI providers in a smart non-stop chain."""
        providers = [
            ("OpenRouter (Auto-Latest)", self._call_openrouter),
            ("Gemini Direct", self._call_gemini),
            ("DeepSeek Direct", self._call_deepseek),
            ("OpenAI GPT Direct", self._call_openai),
            ("Claude Direct", self._call_claude),
            ("GitHub Models Fallback", self._call_github_models)
        ]

        errors = []
        for name, func in providers:
            try:
                print(f"[AI Router] Trying {name}...")
                result = func(prompt, system_prompt, temperature)
                if result and len(result.strip()) > 10:
                    print(f"[AI Router] Success via {name}!")
                    return result
            except Exception as e:
                err_msg = f"{name} failed: {str(e)}"
                print(f"[AI Router] {err_msg}")
                errors.append(err_msg)
                time.sleep(1)

        raise RuntimeError(f"All AI providers failed. Details: {' | '.join(errors)}")

    def _call_openrouter(self, prompt, system_prompt, temperature):
        if not self.keys["openrouter"]:
            raise ValueError("No OPENROUTER_API_KEY set")
        headers = {
            "Authorization": f"Bearer {self.keys['openrouter']}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com"
        }
        for model in self.latest_models:
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                "temperature": temperature
            }
            r = requests.post("https://openrouter.ai", headers=headers, json=payload, timeout=90)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"]
        raise RuntimeError("OpenRouter models exhausted")

    def _call_gemini(self, prompt, system_prompt, temperature):
        if not self.keys["gemini"]:
            raise ValueError("No GEMINI_API_KEY set")
        url = f"https://googleapis.com{self.keys['gemini']}"
        payload = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature}
        }
        r = requests.post(url, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        raise RuntimeError(f"Status {r.status_code}: {r.text[:100]}")

    def _call_deepseek(self, prompt, system_prompt, temperature):
        if not self.keys["deepseek"]:
            raise ValueError("No DEEPSEEK_API_KEY set")
        headers = {"Authorization": f"Bearer {self.keys['deepseek']}", "Content-Type": "application/json"}
        payload = {
            "model": "deepseek-reasoner",
            "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],
            "temperature": temperature
        }
        r = requests.post("https://deepseek.com", headers=headers, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"]
        raise RuntimeError(f"Status {r.status_code}")

    def _call_openai(self, prompt, system_prompt, temperature):
        if not self.keys["openai"]:
            raise ValueError("No OPENAI_API_KEY set")
        headers = {"Authorization": f"Bearer {self.keys['openai']}", "Content-Type": "application/json"}
        payload = {
            "model": "gpt-4o",
            "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],
            "temperature": temperature
        }
        r = requests.post("https://openai.com", headers=headers, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"]
        raise RuntimeError(f"Status {r.status_code}")

    def _call_claude(self, prompt, system_prompt, temperature):
        if not self.keys["claude"]:
            raise ValueError("No ANTHROPIC_API_KEY set")
        headers = {
            "x-api-key": self.keys["claude"],
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "claude-3-7-sonnet-latest",
            "max_tokens": 8192,
            "system": system_prompt,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature
        }
        r = requests.post("https://anthropic.com", headers=headers, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["content"][0]["text"]
        raise RuntimeError(f"Status {r.status_code}")

    def _call_github_models(self, prompt, system_prompt, temperature):
        if not self.keys["github"]:
            raise ValueError("No GITHUB_TOKEN set")
        headers = {"Authorization": f"Bearer {self.keys['github']}", "Content-Type": "application/json"}
        payload = {
            "model": "gpt-4o",
            "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],
            "temperature": temperature
        }
        r = requests.post("https://azure.com", headers=headers, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"]
        raise RuntimeError(f"Status {r.status_code}")

if __name__ == "__main__":
    router = UniversalAIRouter()
    print("Discovered Latest Models:", router.latest_models)
