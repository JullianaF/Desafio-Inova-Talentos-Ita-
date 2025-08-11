# Desafio PROJ_1103711221 — GRADUADO ITAÚ — Julliana Rodrigues

# Título do Projeto: Desafio Técnico – Projeto P&D Multicloud com IA

## 1. Descrição do desafio
Este projeto implementa um pequeno pipeline de dados e modelagem para previsão de custos de nuvem. O objetivo é gerar um dataset sintético de custos (CSV), realizar ingestão e limpeza, aplicar engenharia de features, treinar um modelo de regressão (RandomForest) e salvar artefatos (modelo, previsões e gráficos). O pipeline é dividido em scripts Python reutilizáveis e inclui notebooks para análise exploratória (EDA).

Componentes principais: geração de dados sintéticos (src/data_generation.py), ingestão/limpeza (src/ingest.py), engenharia de features (src/features.py), treino e avaliação do modelo (src/model.py), scripts para executar tudo de uma vez (scripts/*) e um notebook de EDA.

## O fluxo contempla:

1.1 Geração de dados sintéticos (src/data_generation.py)

1.2 Ingestão e limpeza (src/ingest.py)

1.3 Engenharia de features (src/features.py)

1.4 Treinamento e avaliação de modelo (src/model.py)

1.5 Análise exploratória em Jupyter Notebook (notebooks/EDA.ipynb)

O modelo final é um RandomForestRegressor, e os resultados incluem métricas, previsões e um gráfico comparando valores reais e previstos.



## **Objetivo**
Automatizar o processo de coleta, tratamento e análise de dados de custos em provedores de nuvem, fornecendo uma previsão de gastos para auxiliar empresas na tomada de decisões.

O resultado final deve permitir:
- Analisar os custos por provedor de nuvem.
- Criar features relevantes para predição.
- Treinar um modelo (RandomForest) para prever custos.
- Gerar gráficos comparando valores reais e previstos.


## 2. Pré-requisitos
1. Python 3.8+ instalado no sistema.
2. Git (opcional).
3. Windows PowerShell (ou terminal Bash no Linux/Mac).
4. Recomendado: VS Code para editar/visualizar o projeto e Jupyter Notebook para executar notebooks.

## 3. Instalação e Execução

A — Clonar repositório (opcional)

- git clone <URL_DO_REPOSITORIO>
cd Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES


1. Abra o PowerShell na pasta do projeto (ex.: C:\Users\S0NY\Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES):

2. No terminal, execute:

python src\data_generation.py
python src\ingest.py
python src\features.py
python src\model.py

3. Rodar tudo de uma vez com script
- Windows (PowerShell).\scripts\run_pipeline.ps1
- Linux/Mac: chmod +x scripts/run_pipeline.sh
./scripts/run_pipeline.sh

# entrar na pasta do projeto (se necessário)
cd "C:\Users\S0NY\Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES"

B — Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

C — Atualizar pip e instalar dependências
pip install --upgrade pip
pip install -r requirements.txt

D — Rodar o pipeline (tudo de uma vez)
.\scripts\run_pipeline.ps1

E — Rodar scripts individualmente (opcional)
python src/data_generation.py
python src/ingest.py
python src/features.py
python src/model.py

F — Abrir o Jupyter Notebook (EDA)
jupyter notebook

## 4. Estrutura do repositório (árvore)
Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES/
│
├── data/
│   ├── raw/                 # Dados brutos gerados pelo script data_generation.py
│   ├── processed/           # Dados processados e com features
│
├── notebooks/
│   └── EDA.ipynb            # Notebook de análise exploratória de dados
│
├── scripts/
│   ├── run_pipeline.sh      # Script para rodar pipeline no Linux/Mac
│   └── run_pipeline.ps1     # Script para rodar pipeline no Windows (PowerShell)
│
├── src/
│   ├── data_generation.py   # Geração de dados fictícios
│   ├── ingest.py            # Ingestão e leitura dos dados
│   ├── features.py          # Engenharia de atributos
│   ├── model.py             # Treinamento e avaliação do modelo
│
├── .venv/                   # Ambiente virtual Python
├── requirements.txt         # Lista de dependências
├── README.md                # Este arquivo
└── pred_vs_actual.png       # Gráfico com resultados do modelo


## 5. Dependências (recomendadas) e Ambiente Virtual
1. Antes de rodar o projeto, você deve criar e ativar um ambiente virtual Python. 

1️⃣ Criar o ambiente virtual:
(python -m venv .venv)

2️⃣ Ativar o ambiente virtual:
(.venv\Scripts\Activate.ps1)

3️⃣ Instalar dependências:
(pip install -r requirements.txt)


2. (recomendadas)

pandas
numpy
scikit-learn
matplotlib
joblib
jupyter
notebook
flask
requests

pip install -r requirements.txt


## 6. Saídas esperadas (após rodar run_pipeline)
data/raw/cloud_costs_raw.csv — dataset sintético.
data/processed/cloud_costs_cleaned.csv — dados limpos.
data/processed/cloud_costs_features.csv — dados com features para modelagem.
outputs/model.pkl — modelo final (RandomForest).
outputs/predictions.csv — previsões no conjunto de teste.
reports/figures/pred_vs_actual.png — gráfico comparando previsto x real.

## 7. Como visualizar resultados rapidamente

1 - opção: Abrir outputs/predictions.csv no Excel, VS Code ou em Python:
import pandas as pd

pd.read_csv("outputs/predictions.csv").head()
Abrir o gráfico reports/figures/pred_vs_actual.png no Explorer/VS Code.

2 - opção: Abrir CSV no Python:  import pandas as pd
pd.read_csv("outputs/predictions.csv").head()

Abrir gráfico

Local: reports/figures/pred_vs_actual.png



## 8. Notebook de Análise Exploratória
Para abrir o notebook EDA no Jupyter:

- Ative o ambiente virtual (.venv).
- Inicie o Jupyter: jupyter notebook

No notebook, você encontrará:

1. Introdução ao objetivo da análise.
2. Carregamento dos dados processados.
3. Análises estatísticas e histogramas.
4. Treinamento rápido de modelo.
5. Resultados e conclusões

## 9. Como gerar o ZIP finaL
- Linux/Mac: (cd ..zip -r Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES.zip Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES)

- Windows (PowerShell): Compress-Archive -Path Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES -DestinationPath Desafio_PROJ_1103711221_GRADUADO_ITAÚ_JULLIANA_RODRIGUES.zip



Obrigado pela análise e avaliação deste projeto!

Caso tenha dúvidas ou sugestões, sinta-se à vontade para entrar em contato.
Contato

Julliana Rodrigues — juh_jullyanna@hotmail.com
LinkedIn - Julliana Rodrigues

