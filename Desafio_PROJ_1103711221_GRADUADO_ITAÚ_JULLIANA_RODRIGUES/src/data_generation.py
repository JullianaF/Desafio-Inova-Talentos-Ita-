import numpy as np
import pandas as pd
from datetime import datetime
import os

np.random.seed(42)

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "cloud_costs_raw.csv")

n = 2500  # número de linhas

providers = ["aws", "azure", "gcp", "oci", "ibm", "huawei"]
services = ["compute", "storage", "database", "network"]
regions = ["us-east-1", "us-west-2", "eu-west-1", "sa-east-1", "ap-southeast-1"]

rows = []
for i in range(n):
    prov = np.random.choice(providers, p=[0.35,0.25,0.2,0.05,0.1,0.05])
    srv = np.random.choice(services, p=[0.5,0.25,0.15,0.1])
    region = np.random.choice(regions)
    
    # atributos de instância (quando aplicável)
    vcpu = int(np.random.choice([1,2,4,8,16], p=[0.25,0.35,0.25,0.1,0.05]))
    memory_gb = vcpu * np.random.choice([1,2,4], p=[0.5,0.35,0.15])
    hours = np.random.randint(1, 720)  # horas no mês (até 30 dias)
    storage_gb = int(np.random.exponential(scale=50))
    network_gb = int(np.random.exponential(scale=20))
    # base rates por provider/service (valores fictícios)
    base_compute = {"aws":0.04,"azure":0.045,"gcp":0.038,"oci":0.03,"ibm":0.05,"huawei":0.035}
    base_storage = {"aws":0.023,"azure":0.02,"gcp":0.02,"oci":0.015,"ibm":0.025,"huawei":0.02}
    base_network = {"aws":0.09,"azure":0.087,"gcp":0.12,"oci":0.08,"ibm":0.1,"huawei":0.07}
    # custo aproximado
    if srv == "compute":
        cost = (base_compute[prov] * vcpu * hours) + (memory_gb * 0.001 * hours) + np.random.normal(0, 2)
    elif srv == "storage":
        cost = storage_gb * base_storage[prov] + np.random.normal(0, 1)
    elif srv == "database":
        cost = (base_compute[prov]*vcpu*hours*0.8) + storage_gb*base_storage[prov]*0.5 + np.random.normal(0, 3)
    else: # network
        cost = network_gb * base_network[prov] + np.random.normal(0, 1)

    cost = max(0.01, round(cost, 2))
    timestamp = datetime(2025, np.random.randint(1, 9), np.random.randint(1,28))  # meses variados (até agosto/2025)
    rows.append({
        "provider": prov,
        "service": srv,
        "region": region,
        "vcpu": vcpu,
        "memory_gb": memory_gb,
        "hours_used_month": hours,
        "storage_gb": storage_gb,
        "network_gb": network_gb,
        "cost_usd": cost,
        "date": timestamp.strftime("%Y-%m-%d")
    })

df = pd.DataFrame(rows)
df.to_csv(OUT_PATH, index=False)
print(f"[OK] Dataset salvo em: {OUT_PATH}  (linhas: {len(df)})")
