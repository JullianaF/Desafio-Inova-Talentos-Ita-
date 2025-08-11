import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# =========================
# Funções auxiliares
# =========================
def salvar_grafico(fig, caminho):
    """
    Salva um gráfico no formato PNG.

    Parâmetros:
        fig (matplotlib.figure.Figure): Figura gerada.
        caminho (str): Caminho para salvar a imagem.
    """
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    fig.savefig(caminho)

def evaluate(model, X_t, y_t, name):
    """
    Avalia um modelo e imprime métricas.

    Parâmetros:
        model: Modelo treinado
        X_t: Features de teste
        y_t: Valores reais
        name: Nome do modelo
    """
    preds = model.predict(X_t)
    mae = mean_absolute_error(y_t, preds)
    rmse = np.sqrt(mean_squared_error(y_t, preds))
    r2 = r2_score(y_t, preds)
    print(f"[{name}] MAE: {mae:.3f}  RMSE: {rmse:.3f}  R2: {r2:.3f}")
    return preds

# =========================
# Constantes e paths
# =========================
BASE = os.path.dirname(os.path.dirname(__file__))
IN_PATH = os.path.join(BASE, "data", "processed", "cloud_costs_features.csv")
OUT_DIR = os.path.join(BASE, "outputs")
FIG_DIR = os.path.join(BASE, "reports", "figures")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)

# =========================
# Leitura e preparação dos dados
# =========================
df = pd.read_csv(IN_PATH)
features = ['vcpu', 'memory_gb', 'hours_used_month', 'storage_gb',
            'network_gb', 'provider_code', 'service_code', 'month']
X = df[features].fillna(0)
y = df['cost_usd'].fillna(0)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# =========================
# Treinamento de modelos
# =========================
lr = LinearRegression()
lr.fit(X_train, y_train)

rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)

# =========================
# Avaliação
# =========================
preds_lr = evaluate(lr, X_test, y_test, "LinearReg")
preds_rf = evaluate(rf, X_test, y_test, "RandomForest")

# Escolher modelo final
model_final = rf
joblib.dump(model_final, os.path.join(OUT_DIR, "model.pkl"))

# =========================
# Salvar previsões
# =========================
out_pred = X_test.copy()
out_pred['actual'] = y_test.values
out_pred['pred_rf'] = preds_rf
out_pred.to_csv(os.path.join(OUT_DIR, "predictions.csv"), index=False)

# =========================
# Plotar gráfico
# =========================
fig, ax = plt.subplots(figsize=(6, 6))
ax.scatter(out_pred['actual'], out_pred['pred_rf'], alpha=0.3)
ax.set_xlabel("Actual cost_usd")
ax.set_ylabel("Predicted cost_usd")
ax.set_title("Pred vs Actual - RandomForest")
plt.tight_layout()

salvar_grafico(fig, os.path.join(FIG_DIR, "pred_vs_actual.png"))
plt.close(fig)

print(f"[OK] Modelo salvo em {OUT_DIR}/model.pkl")
print(f"[OK] Predictions em {OUT_DIR}/predictions.csv")
print(f"[OK] Gráfico em {FIG_DIR}/pred_vs_actual.png")
