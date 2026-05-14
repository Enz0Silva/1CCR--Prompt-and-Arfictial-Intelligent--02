"""
main.py — Ponto de entrada do Prompt Toolkit
Executa: carregar configs → técnicas × tarefas × inputs → relatório
"""

import json
import os
from dotenv import load_dotenv

load_dotenv()

from src.llm_client   import LLMClient
from src.tasks        import TAREFAS
from src.techniques   import zero_shot, few_shot, chain_of_thought, role_prompting
from src.evaluator    import contar_tokens, medir_acuracia, testar_temperatura
from src import report as rpt

DATA_PATH = os.path.join("data", "inputs.json")
TECNICAS  = ["zero_shot", "few_shot", "chain_of_thought", "role_prompting"]


def executar_toolkit():
    client = LLMClient()

    with open(DATA_PATH, encoding="utf-8") as f:
        todos_inputs = json.load(f)

    resultados = []

    for nome_tarefa, tarefa in TAREFAS.items():
        inputs = todos_inputs.get(nome_tarefa, [])
        print(f"\n{'='*60}")
        print(f"📌 TAREFA: {nome_tarefa}  ({len(inputs)} inputs)")
        print(f"{'='*60}")

        for tecnica in TECNICAS:
            print(f"\n  🔧 Técnica: {tecnica.upper()}")

            for item in inputs:
                texto   = item["input"]
                esperado = item["esperado"]

                # ── Montar prompt ──────────────────────────────────────────
                system = ""
                if tecnica == "zero_shot":
                    prompt = zero_shot(tarefa, texto)
                elif tecnica == "few_shot":
                    prompt = few_shot(tarefa, texto)
                elif tecnica == "chain_of_thought":
                    prompt = chain_of_thought(tarefa, texto)
                else:  # role_prompting
                    system, prompt = role_prompting(tarefa, texto)

                tokens_prompt = contar_tokens(prompt + system)

                # ── Chamar LLM ─────────────────────────────────────────────
                r = client.chat(prompt, system=system, temp=0.3)
                resposta       = r["resposta"]
                tokens_resposta = r["tokens_resposta"] or contar_tokens(resposta)
                tokens_total   = tokens_prompt + tokens_resposta

                acuracia = medir_acuracia(resposta, esperado)

                print(f"    Input:    {texto[:60]}{'...' if len(texto)>60 else ''}")
                print(f"    Resposta: {resposta[:80]}")
                print(f"    Acurácia: {acuracia:.0%} | Tokens: {tokens_total} | {r['tempo_ms']}ms")

                resultados.append({
                    "tarefa":         nome_tarefa,
                    "tecnica":        tecnica,
                    "input":          texto[:80],
                    "esperado":       str(esperado)[:60],
                    "resposta":       resposta[:80],
                    "acuracia":       acuracia,
                    "tokens_prompt":  tokens_prompt,
                    "tokens_resposta": tokens_resposta,
                    "tokens_total":   tokens_total,
                    "tempo_ms":       r["tempo_ms"],
                })

    # ── Relatório ──────────────────────────────────────────────────────────
    print("\n\n" + "="*60)
    print("📊 GERANDO RELATÓRIO")
    print("="*60)

    df = rpt.gerar_tabela(resultados)
    rpt.grafico_acuracia(df)
    rpt.grafico_custo(df)
    recomendacoes = rpt.recomendar(df)

    # ── Teste de temperatura na melhor técnica global ─────────────────────
    melhor_global = df.sort_values("acuracia", ascending=False).iloc[0]
    tarefa_ref    = TAREFAS[melhor_global["tarefa"]]
    tecnica_ref   = melhor_global["tecnica"]
    input_ref     = melhor_global["input"]

    print(f"\n🌡️  Teste de temperatura — melhor prompt: {tecnica_ref} / {melhor_global['tarefa']}")

    system_temp, prompt_temp = "", ""
    if tecnica_ref == "zero_shot":
        prompt_temp = zero_shot(tarefa_ref, input_ref)
    elif tecnica_ref == "few_shot":
        prompt_temp = few_shot(tarefa_ref, input_ref)
    elif tecnica_ref == "chain_of_thought":
        prompt_temp = chain_of_thought(tarefa_ref, input_ref)
    else:
        system_temp, prompt_temp = role_prompting(tarefa_ref, input_ref)

    res_temp = testar_temperatura(client, prompt_temp, system=system_temp,
                                  temps=[0.1, 0.5, 1.0], n_repeticoes=3)
    rpt.grafico_temperatura(res_temp)

    print("\n✅ Execução concluída! Resultados em output/")


if __name__ == "__main__":
    executar_toolkit()
