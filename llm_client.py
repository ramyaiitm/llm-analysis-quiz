import os
import json
import requests
try:
    import openai
except Exception:
    openai = None


class LLMClient:
    def __init__(self, api_url=None, api_key=None, model=None):
        self.api_url = api_url or os.environ.get("LLM_API_URL")
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        self.model = model or os.environ.get("LLM_MODEL") or "gpt-4o-mini"

    def generate(self, system_prompt: str, user_prompt: str, max_tokens: int = 1024):
        """Return the assistant text for the provided system and user prompts.

        This attempts to use the `openai` package when `OPENAI_API_KEY` is set
        and `openai` is available. Otherwise it falls back to a generic HTTP POST
        to `self.api_url` with a Chat-like payload.
        """
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        # Prefer openai package when available
        if openai and self.api_key:
            openai.api_key = self.api_key
            try:
                resp = openai.ChatCompletion.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=max_tokens,
                    temperature=0.0,
                )
                return resp.choices[0].message.content
            except Exception as e:
                # fallback to HTTP
                print("openai package call failed, falling back to HTTP:", e)

        # HTTP fallback
        if not self.api_url:
            raise RuntimeError("No LLM API URL configured (LLM_API_URL or api_url)")

        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": 0.0,
        }

        r = requests.post(self.api_url, headers=headers, data=json.dumps(payload), timeout=60)
        r.raise_for_status()
        j = r.json()
        # Support typical OpenAI shape
        if "choices" in j and len(j["choices"]) > 0:
            return j["choices"][0].get("message", {}).get("content", "")
        # otherwise try some common fields
        return j.get("text") or json.dumps(j)
