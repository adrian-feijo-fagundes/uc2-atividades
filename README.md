# uc2-atividades

py -m venv .local

source .venv/Scripts/activate

py -m pip install pandas

# Oitava entrega — Análise de Dados com Pandas

Atividades da Aula 08 da UC2 — Análise de Dados com Pandas.

## Arquivos

- `vendas_aula08.csv`: arquivo de dados fornecido pelo professor.
- `ex01.py` até `ex06.py`: resolução dos seis exercícios da aula.
- `requirements.txt`: dependência necessária para executar os exercícios.

## Preparando o ambiente

Na pasta `oitava_entrega`, crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

No Git Bash:

```bash
source .venv/Scripts/activate
```

Instale o Pandas:

```bash
python -m pip install -r requirements.txt
```

## Executando

Execute cada exercício separadamente, mantendo o terminal aberto nesta pasta. Exemplo:

```bash
python ex01.py
```

Para executar os outros, troque `ex01.py` por `ex02.py`, `ex03.py` e assim por diante.

O exercício 06 gera o arquivo `vendas_acima_20.csv` nesta mesma pasta.
