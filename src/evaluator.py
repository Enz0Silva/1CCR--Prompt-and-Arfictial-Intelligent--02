"""
evaluator.py — Métricas de qualidade, tokens e consistência
"""

import json
import tiktoken
from src.llm_client import LLMClient

_ENC = tiktoken.get_encoding("cl100k_base")


def contar_tokens(texto: str) -> int:
    """Conta tokens via tiktoken (cl100k_base)."""
    return len(_ENC.encode(texto))


def medir_acuracia(resposta: str, esperado) -> float:
    """
    Retorna 1.0 (acerto total), 0.5 (parcial) ou 0.0 (erro).
    - Se esperado for str: compara normalizado.
    - Se esperado for dict: verifica chaves encontradas na resposta JSON.
    """
    resposta = resposta.strip()

    if isinstance(esperado, str):
        return 1.0 if resposta.upper() == esperado.upper() else 0.0

    if isinstance(esperado, dict):
        try:
            # tenta parsear JSON da resposta
            parsed = json.loads(resposta)
        except json.JSONDecodeError:
            # tenta extrair JSON do meio do texto
            import re
            m = re.search(r"\{.*?\}", resposta, re.DOTALL)
            if not m:
                return 0.0
            try:
                parsed = json.loads(m.group())
            except json.JSONDecodeError:
                return 0.0

        acertos = sum(
            1 for k, v in esperado.items()
            if v is None or str(parsed.get(k, "")).lower() == str(v).lower()
        )
        return round(acertos / len(esperado), 2)

    # fallback: verifica se palavras-chave do esperado aparecem na resposta
    palavras = str(esperado).lower().split()
    encontradas = sum(1 for p in palavras if p in resposta.lower())
    return round(encontradas / max(len(palavras), 1), 2)


def medir_consistencia(respostas: list[str]) -> float:
    """
    Roda a mesma pergunta N vezes e retorna % de respostas iguais à moda.
    """
    if not respostas:
        return 0.0
    moda = max(set(respostas), key=respostas.count)
    return round(respostas.count(moda) / len(respostas), 2)


def testar_temperatura(
    client: LLMClient,
    prompt: str,
    system: str = "",
    temps: list[float] = None,
    n_repeticoes: int = 3,
) -> list[dict]:
    """
    Testa o prompt com diferentes temperaturas e retorna métricas.
    """
    if temps is None:
        temps = [0.1, 0.5, 1.0]

    resultados = []
    for temp in temps:
        respostas = []
        tokens_total = 0
        tempo_total  = 0
        for _ in range(n_repeticoes):
            r = client.chat(prompt, system=system, temp=temp)
            respostas.append(r["resposta"])
            tokens_total += r["tokens_prompt"] + r["tokens_resposta"]
            tempo_total  += r["tempo_ms"]

        consistencia = medir_consistencia(respostas)
        resultados.append({
            "temperatura":   temp,
            "consistencia":  consistencia,
            "tokens_medio":  round(tokens_total / n_repeticoes),
            "tempo_medio_ms": round(tempo_total  / n_repeticoes),
            "respostas":     respostas,
        })

    return resultados
