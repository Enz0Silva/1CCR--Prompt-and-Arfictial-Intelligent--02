"""
tasks.py — 3 tarefas do domínio e-commerce (Aula 08)
"""

TAREFAS = {

    # ── 1. CLASSIFICAÇÃO DE SENTIMENTO ───────────────────────────────────────
    "classificacao_sentimento": {
        "nome":    "classificacao_sentimento",
        "tipo":    "classificacao",
        "instrucao": (
            "Classifique o sentimento do review de produto como: "
            "POSITIVO, NEGATIVO, NEUTRO ou MISTO."
        ),
        "formato_output": (
            "Responda APENAS com uma das palavras: POSITIVO, NEGATIVO, NEUTRO ou MISTO."
        ),
        "exemplos_fewshot": [
            {"input": "Produto excelente, chegou antes do prazo!", "output": "POSITIVO"},
            {"input": "Veio com defeito e o suporte não resolveu.", "output": "NEGATIVO"},
            {"input": "Preço bom mas a qualidade poderia ser melhor.", "output": "MISTO"},
        ],
        "passos_cot": [
            "Identifique expressões claramente positivas.",
            "Identifique expressões claramente negativas.",
            "Avalie se há equilíbrio entre os dois lados.",
            "Classifique: se só positivo → POSITIVO; só negativo → NEGATIVO; "
            "nenhum dos dois → NEUTRO; ambos → MISTO.",
        ],
        "persona": "analista_cx",
    },

    # ── 2. EXTRAÇÃO DE DADOS ESTRUTURADOS ────────────────────────────────────
    "extracao_dados": {
        "nome":    "extracao_dados",
        "tipo":    "extracao",
        "instrucao": (
            "Extraia as informações do produto mencionado no texto e retorne "
            "um JSON com as chaves: produto, preco, defeito. "
            "Se alguma informação não estiver presente, use null."
        ),
        "formato_output": (
            'Responda APENAS com JSON válido. Exemplo: '
            '{"produto": "...", "preco": "...", "defeito": "..."}'
        ),
        "exemplos_fewshot": [
            {
                "input":  "Notebook Dell de R$3.500 com pixels mortos na tela.",
                "output": '{"produto": "Notebook Dell", "preco": "R$3.500", "defeito": "pixels mortos"}',
            },
            {
                "input":  "Comprei um tênis Nike por 280 reais, veio sem o cadarço.",
                "output": '{"produto": "Tênis Nike", "preco": "R$280", "defeito": "sem cadarço"}',
            },
            {
                "input":  "Ótimo smartphone Samsung, sem reclamações.",
                "output": '{"produto": "Smartphone Samsung", "preco": null, "defeito": null}',
            },
        ],
        "passos_cot": [
            "Identifique o nome do produto ou marca mencionada.",
            "Procure por valores monetários (R$, reais, etc.).",
            "Identifique qualquer problema ou defeito relatado.",
            "Monte o JSON com os campos encontrados; use null se ausente.",
        ],
        "persona": "analista_dados",
    },

    # ── 3. SUMARIZAÇÃO EXECUTIVA ──────────────────────────────────────────────
    "sumarizacao": {
        "nome":    "sumarizacao",
        "tipo":    "sumarizacao",
        "instrucao": (
            "Gere um resumo executivo em até 3 bullet points do review abaixo, "
            "destacando: ponto principal positivo, ponto principal negativo e "
            "recomendação final."
        ),
        "formato_output": (
            "Use exatamente este formato:\n"
            "• POSITIVO: ...\n"
            "• NEGATIVO: ...\n"
            "• RECOMENDAÇÃO: ..."
        ),
        "exemplos_fewshot": [
            {
                "input": (
                    "Comprei o fone Bluetooth XYZ. O som é incrível e a bateria dura "
                    "o dia todo. Porém o cabo de carregamento quebrou em 2 semanas."
                ),
                "output": (
                    "• POSITIVO: Qualidade de áudio e autonomia de bateria excelentes.\n"
                    "• NEGATIVO: Cabo de carregamento frágil.\n"
                    "• RECOMENDAÇÃO: Vale a compra se adquirir cabo reserva."
                ),
            },
        ],
        "passos_cot": [
            "Leia o review completo e identifique o produto.",
            "Liste os pontos positivos mencionados.",
            "Liste os pontos negativos ou reclamações.",
            "Elabore uma recomendação objetiva baseada no balanço.",
            "Formate em 3 bullets conforme solicitado.",
        ],
        "persona": "analista_cx",
    },
}
