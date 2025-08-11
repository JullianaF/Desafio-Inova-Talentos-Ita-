"""
Script de ingestão e limpeza inicial de dados.

Objetivo:
    - Ler o CSV bruto com custos de nuvem.
    - Padronizar formatos (datas, textos).
    - Tratar valores ausentes e inconsistentes.
    - Salvar um CSV limpo para uso em análises posteriores.

Entrada:
    data/raw/cloud_costs_raw.csv

Saída:
    data/processed/cloud_costs_cleaned.csv
"""

import pandas as pd
import os

# =========================
# Definição de paths
# =========================
BASE = os.path.dirname(os.path.dirname(__file__))  # Caminho base do projeto
IN_PATH = os.path.join(BASE, "data", "raw", "cloud_costs_raw.csv")  # Arquivo bruto
OUT_DIR = os.path.join(BASE, "data", "processed")  # Pasta de saída
os.makedirs(OUT_DIR, exist_ok=True)  # Garante que a pasta existe
OUT_PATH = os.path.join(OUT_DIR, "cloud_costs_cleaned.csv")  # Arquivo de saída

# =========================
# Leitura do CSV bruto
# =========================
df = pd.read_csv(IN_PATH)

# =========================
# Limpeza e padronização
# =========================
# Converter coluna de datas para formato datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Padronizar textos: tudo minúsculo e sem espaços extras
df['provider'] = df['provider'].str.lower().str.strip()
df['service'] = df['service'].str.lower().str.strip()

# Remover linhas com custo nulo ou negativo
df = df[df['cost_usd'].notna() & (df['cost_usd'] >= 0)]

# Preencher valores ausentes nas colunas numéricas com 0 e converter para inteiro
for col in ['vcpu', 'memory_gb', 'hours_used_month', 'storage_gb', 'network_gb']:
    if col in df.columns:
        df[col] = df[col].fillna(0).astype(int)

# =========================
# Salvando dados limpos
# =========================
df.to_csv(OUT_PATH, index=False)

# Mensagem final
print(f"[OK] Dados limpos salvos em: {OUT_PATH} (linhas: {len(df)})")

