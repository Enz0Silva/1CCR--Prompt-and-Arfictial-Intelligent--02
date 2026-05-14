# 🛒 Prompt Toolkit — E-commerce Reviews
**Checkpoint 02 · FIAP · Turma 1CCR · Prompt Engineering & AI**

Toolkit Python que aplica automaticamente 4 técnicas de prompting (Zero-Shot, Few-Shot, Chain-of-Thought e Role Prompting) sobre tarefas de e-commerce, compara resultados e recomenda a melhor abordagem.

---

## 🗂️ Estrutura do Projeto

```
prompt-toolkit/
├── main.py                  # Ponto de entrada
├── requirements.txt
├── .env.example
├── src/
│   ├── __init__.py
│   ├── llm_client.py        # Conexão com Ollama API
│   ├── prompt_builder.py    # Monta prompts estruturados
│   ├── techniques.py        # 4 técnicas de prompting
│   ├── tasks.py             # 3 tarefas do domínio
│   ├── evaluator.py         # Métricas e avaliação
│   └── report.py            # Tabelas e gráficos
├── data/
│   └── inputs.json          # 5+ inputs reais por tarefa
├── prompts/
│   ├── system_prompts.json  # Personas para Role Prompting
│   └── templates.json       # Templates por tarefa
└── output/
    ├── resultados.csv
    └── graficos/
```

---

## ⚙️ Instalação

### 1. Pré-requisitos
- Python 3.10+
- [Ollama](https://ollama.com) instalado e rodando localmente

### 2. Clonar e configurar

```bash
git clone <https://github.com/Enz0Silva/1CCR--Prompt-and-Arfictial-Intelligent--02.git>
cd prompt-toolkit
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

### 3. Variáveis de ambiente

```bash
cp .env.example .env
# Edite .env se necessário (padrão: localhost:11434)
```

### 4. Baixar o modelo no Ollama

```bash
ollama pull gpt-oss:120b
```

---

## ▶️ Execução

```bash
python main.py
```

O toolkit irá:
1. Carregar inputs de `data/inputs.json`
2. Aplicar as 4 técnicas × 3 tarefas × 5+ inputs
3. Medir acurácia, tokens e tempo de cada combinação
4. Gerar `output/resultados.csv` e 3 gráficos PNG
5. Exibir recomendação da melhor técnica por tarefa
6. Executar teste de temperatura (0.1 / 0.5 / 1.0) no melhor prompt

---

## 🎯 Domínio: E-commerce

### Tarefas implementadas

| Tarefa | Tipo | Inputs |
|---|---|---|
| `classificacao_sentimento` | Classificação | 6 reviews reais |
| `extracao_dados` | Extração (JSON) | 5 descrições de produto |
| `sumarizacao` | Sumarização | 5 reviews longos |

### 4 Técnicas

| Técnica | Descrição |
|---|---|
| Zero-Shot | Instrução direta, sem exemplos |
| Few-Shot | 2-3 exemplos antes do input |
| Chain-of-Thought | Raciocínio passo a passo explícito |
| Role Prompting | Persona especialista no system prompt |

---

## 📦 Stack

- **LLM**: Ollama — `gpt-oss:120b`
- **Tokens**: tiktoken (cl100k_base)
- **Visualização**: matplotlib + pandas
- **HTTP**: requests
- **Config**: python-dotenv
