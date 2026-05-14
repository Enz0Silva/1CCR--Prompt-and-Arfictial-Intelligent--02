"""
techniques.py — 4 técnicas de prompting (Aulas 06 + 07)
"""

import json
import os
from src.prompt_builder import montar_prompt, adicionar_exemplos, adicionar_cot

# Carrega personas uma única vez
_PERSONAS_PATH = os.path.join(os.path.dirname(__file__), "..", "prompts", "system_prompts.json")
with open(_PERSONAS_PATH, encoding="utf-8") as f:
    PERSONAS = json.load(f)


def zero_shot(tarefa: dict, input_texto: str) -> str:
    """
    Zero-Shot: instrução direta, sem exemplos.
    """
    return montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto="Domínio: e-commerce brasileiro.",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"],
    )


def few_shot(tarefa: dict, input_texto: str) -> str:
    """
    Few-Shot: 2-3 exemplos antes do input real.
    """
    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto="Domínio: e-commerce brasileiro.",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"],
    )
    return adicionar_exemplos(prompt, tarefa.get("exemplos_fewshot", []))


def chain_of_thought(tarefa: dict, input_texto: str) -> str:
    """
    Chain-of-Thought: raciocínio explícito passo a passo.
    """
    prompt = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto="Domínio: e-commerce brasileiro.",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"],
    )
    return adicionar_cot(prompt, tarefa.get("passos_cot", []))


def role_prompting(tarefa: dict, input_texto: str) -> tuple[str, str]:
    """
    Role Prompting: persona detalhada no system prompt.
    Retorna (system_prompt, user_prompt).
    """
    chave_persona = tarefa.get("persona", "analista_cx")
    persona = PERSONAS.get(chave_persona, PERSONAS[list(PERSONAS.keys())[0]])
    system = persona["system_prompt"]

    user = montar_prompt(
        instrucao=tarefa["instrucao"],
        contexto="",
        input_dados=input_texto,
        formato_output=tarefa["formato_output"],
    )
    return system, user
