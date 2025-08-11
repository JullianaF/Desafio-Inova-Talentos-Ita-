"""
Geração de features (variáveis derivadas) a partir dos dados limpos.

Entrada:
    data/processed/cloud_costs_cleaned.csv

Saída:
    data/processed/cloud_costs_features.csv

Objetivo:
    - Criar novas colunas úteis para modelagem preditiva.
    - Codificar variáveis categóricas.
    - Extrair informações temporais.
"""

import pandas as pd
import os

# =========================
# Definição de paths
# =========================
BASE = os.path.dirname(os.path.dirname(__file__))  # Caminho para a raiz do projeto
IN_PATH = os.path.join(BASE, "data", "processed", "cloud_costs_cleaned.csv")
OUT_PATH = os.path.join(BASE, "data", "processed", "cloud_costs_features.csv")

# =========================
# Leitura dos dados
# =========================
df = pd.read_csv(IN_PATH, parse_dates=['date'])  # Já interpreta 'date' como datetime

# =========================
# Engenharia de features
# =========================

# Horas totais de computação (vcpu * horas no mês)
df['compute_hours'] = df['vcpu'] * df['hours_used_month']

# Custo por vCPU-hora (evitando divisão por zero)
df['cost_per_vcpu_hour'] = df['cost_usd'] / df['compute_hours'].replace(0, 1)

# Custo por GB de armazenamento (evitando divisão por zero)
df['cost_per_storage_gb'] = df['cost_usd'] / df['storage_gb'].replace(0, 1)

# Codificação numérica de variáveis categóricas (provider, service)
df['provider_code'] = df['provider'].astype('category').cat.codes
df['service_code'] = df['service'].astype('category').cat.codes

# Extração do mês como número (1 a 12)
df['month'] = df['date'].dt.month

# =========================
# Salvando resultado
