"""
report.py — Tabelas CSV e gráficos comparativos (matplotlib + pandas)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")

OUTPUT_DIR   = os.path.join(os.path.dirname(__file__), "..", "output")
GRAFICOS_DIR = os.path.join(OUTPUT_DIR, "graficos")
os.makedirs(GRAFICOS_DIR, exist_ok=True)


def gerar_tabela(resultados: list[dict]) -> pd.DataFrame:
    """
    Gera DataFrame e salva resultados.csv.
    resultados: lista de dicts com chaves padronizadas.
    """
    df = pd.DataFrame(resultados)
    csv_path = os.path.join(OUTPUT_DIR, "resultados.csv")
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"\n📄 Tabela salva em: {csv_path}")
    print(df.to_string(index=False))
    return df


def grafico_acuracia(df: pd.DataFrame):
    """Barras agrupadas: acurácia média por técnica × tarefa."""
    pivot = df.pivot_table(values="acuracia", index="tecnica", columns="tarefa", aggfunc="mean")
    ax = pivot.plot(kind="bar", figsize=(10, 5), colormap="Set2")
    ax.set_title("Acurácia Média por Técnica e Tarefa", fontsize=14)
    ax.set_xlabel("Técnica")
    ax.set_ylabel("Acurácia (0-1)")
    ax.set_ylim(0, 1.1)
    ax.legend(title="Tarefa", bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.xticks(rotation=0)
    plt.tight_layout()
    caminho = os.path.join(GRAFICOS_DIR, "acuracia.png")
    plt.savefig(caminho, dpi=150)
    plt.close()
    print(f"📊 Gráfico salvo: {caminho}")


def grafico_custo(df: pd.DataFrame):
    """Tokens médios por técnica."""
    tokens = df.groupby("tecnica")["tokens_total"].mean().sort_values()
    ax = tokens.plot(kind="bar", figsize=(8, 4), color="steelblue")
    ax.set_title("Custo Médio em Tokens por Técnica", fontsize=14)
    ax.set_xlabel("Técnica")
    ax.set_ylabel("Tokens médios")
    plt.xticks(rotation=0)
    plt.tight_layout()
    caminho = os.path.join(GRAFICOS_DIR, "custo_tokens.png")
    plt.savefig(caminho, dpi=150)
    plt.close()
    print(f"📊 Gráfico salvo: {caminho}")


def grafico_temperatura(resultados_temp: list[dict]):
    """Consistência por temperatura."""
    df_t = pd.DataFrame(resultados_temp)
    ax = df_t.plot(x="temperatura", y="consistencia", kind="line",
                   marker="o", figsize=(7, 4), legend=False, color="tomato")
    ax.set_title("Consistência por Temperatura (melhor prompt)", fontsize=14)
    ax.set_xlabel("Temperatura")
    ax.set_ylabel("Consistência (0-1)")
    ax.set_ylim(0, 1.1)
    plt.tight_layout()
    caminho = os.path.join(GRAFICOS_DIR, "temperatura.png")
    plt.savefig(caminho, dpi=150)
    plt.close()
    print(f"📊 Gráfico salvo: {caminho}")


def recomendar(df: pd.DataFrame) -> dict:
    """
    Retorna a melhor técnica por tarefa com justificativa.
    Critério: maior acurácia; em empate, menor tokens_total.
    """
    recomendacoes = {}
    for tarefa in df["tarefa"].unique():
        sub = df[df["tarefa"] == tarefa].copy()
        sub = sub.sort_values(["acuracia", "tokens_total"], ascending=[False, True])
        melhor = sub.iloc[0]
        recomendacoes[tarefa] = {
            "tecnica":   melhor["tecnica"],
            "acuracia":  melhor["acuracia"],
            "tokens":    melhor["tokens_total"],
            "motivo": (
                f"Maior acurácia ({melhor['acuracia']:.0%}) "
                f"com {int(melhor['tokens_total'])} tokens em média."
            ),
        }

    print("\n🏆 RECOMENDAÇÕES POR TAREFA:")
    for tarefa, rec in recomendacoes.items():
        print(f"  {tarefa}: {rec['tecnica'].upper()} — {rec['motivo']}")

    return recomendacoes
