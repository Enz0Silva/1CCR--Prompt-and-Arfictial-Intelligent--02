"""
prompt_builder.py — Monta prompts seguindo anatomia estruturada (Aula 05)
"""


def montar_prompt(
    instrucao: str,
    contexto: str = "",
    input_dados: str = "",
    formato_output: str = "",
) -> str:
    """
    Monta prompt estruturado separando cada componente.
    Nenhum componente obrigatório pode estar vazio.
    """
    if not instrucao:
        raise ValueError("instrucao não pode ser vazia")
    if not input_dados:
        raise ValueError("input_dados não pode ser vazio")

    partes = [f"## Instrução\n{instrucao}"]

    if contexto:
        partes.append(f"## Contexto\n{contexto}")

    partes.append(f"## Entrada\n{input_dados}")

    if formato_output:
        partes.append(f"## Formato de Saída\n{formato_output}")

    return "\n\n".join(partes)


def adicionar_exemplos(prompt: str, exemplos: list[dict]) -> str:
    """
    Injeta exemplos few-shot no prompt.
    exemplos: [{"input": "...", "output": "..."}]
    """
    if not exemplos:
        return prompt

    bloco = "## Exemplos\n"
    for ex in exemplos:
        bloco += f'Input: "{ex["input"]}"\nOutput: "{ex["output"]}"\n\n'

    # Insere exemplos antes da seção de entrada
    return prompt.replace("## Entrada", bloco + "## Entrada")


def adicionar_cot(prompt: str, passos: list[str]) -> str:
    """
    Injeta instrução de raciocínio passo a passo no prompt.
    """
    if not passos:
        return prompt

    bloco = "## Raciocínio (passo a passo)\nAnalise seguindo estes passos:\n"
    for i, passo in enumerate(passos, 1):
        bloco += f"{i}. {passo}\n"
    bloco += "\n"

    return prompt.replace("## Entrada", bloco + "## Entrada")
