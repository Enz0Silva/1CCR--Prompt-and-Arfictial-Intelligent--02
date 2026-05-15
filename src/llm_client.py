"""
llm_client.py — Conexão com Ollama API
"""

import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST  = os.getenv("OLLAMA_HOST",  "https://ollama.com")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gpt-oss:120b")
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")


class LLMClient:
    def __init__(self, host: str = OLLAMA_HOST, model: str = OLLAMA_MODEL):
        self.host  = host
        self.model = model
        self.api_key = OLLAMA_API_KEY

    def chat(
        self,
        prompt: str,
        system: str = "",
        temp: float = 0.7,
        max_tokens: int = 512,
    ) -> dict:
        """
        Envia prompt ao Ollama e retorna dict com resposta + métricas.
        """
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model":   self.model,
            "messages": messages,
            "options": {"temperature": temp, "num_predict": max_tokens},
            "stream":  False,
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        inicio = time.time()
        try:
            resp = requests.post(
                f"{self.host}/api/chat",
                json=payload,
                headers=headers,
                timeout=120,
            )
            resp.raise_for_status()
        except requests.exceptions.Timeout:
            return {"resposta": "[ERRO: timeout]", "tokens_prompt": 0,
                    "tokens_resposta": 0, "tempo_ms": 0}
        except requests.exceptions.RequestException as e:
            return {"resposta": f"[ERRO: {e}]", "tokens_prompt": 0,
                    "tokens_resposta": 0, "tempo_ms": 0}

        tempo_ms = int((time.time() - inicio) * 1000)
        data     = resp.json()
        conteudo = data.get("message", {}).get("content", "")

        return {
            "resposta":        conteudo.strip(),
            "tokens_prompt":   data.get("prompt_eval_count",  0),
            "tokens_resposta": data.get("eval_count",         0),
            "tempo_ms":        tempo_ms,
        }
