"""Gera dados 100% FICTÍCIOS (semente fixa) que imitam a estrutura de um e-commerce
de produtos impressos em 3D vendidos em marketplaces. Nenhum dado real é usado."""
import numpy as np, pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)

produtos = pd.DataFrame({
    "sku": [f"P{i:03d}" for i in range(1, 13)],
    "produto": ["Contador de Carreiras", "Porta-Marcadores", "Anel Guia Argola", "Aplicador de Olhos",
                "Blocador 15x15", "Blocador 12x12", "Organizador de Novelo", "Chaveiro Coração",
                "Kit 3 Marcadores", "Estojo de Agulhas", "Enchedor Amigurumi", "Caixa Ponto Cruz"],
    "custo_unit": [3.2, 2.1, 1.4, 4.8, 9.5, 7.0, 6.3, 2.5, 5.2, 8.1, 3.9, 11.0],
    "preco_base": [24.9, 19.9, 14.9, 29.9, 64.9, 49.9, 39.9, 16.9, 34.9, 44.9, 22.9, 59.9],
})
pesos = np.array([18, 10, 22, 6, 8, 5, 4, 12, 7, 3, 3, 2], dtype=float)
produtos["peso_venda"] = pesos / pesos.sum()
produtos.drop(columns="peso_venda").to_csv(DATA / "produtos.csv", index=False)

# ---- vendas (12 meses, tendência de crescimento + sazonalidade) ----
datas = pd.date_range("2025-01-01", "2025-12-31", freq="D")
linhas = []
for i, d in enumerate(datas):
    base = 3 + 4 * i / len(datas)
    sazonal = 1.5 if d.month in (5, 11, 12) else 1.0
    n = rng.poisson(base * sazonal)
    for _ in range(n):
        p = produtos.sample(1, weights="peso_venda", random_state=int(rng.integers(1e9))).iloc[0]
        qtd = int(rng.choice([1, 2, 3], p=[.8, .15, .05]))
        preco = round(p.preco_base * rng.choice([1, .9, .85], p=[.7, .2, .1]), 2)
        linhas.append((f"PED{len(linhas)+1:05d}", d.date(), p.sku,
                       rng.choice(["Shopee", "TikTok Shop"], p=[.65, .35]), qtd, preco))
vendas = pd.DataFrame(linhas, columns=["pedido", "data", "sku", "canal", "qtd", "preco_unit"])
vendas.to_csv(DATA / "vendas.csv", index=False)

# ---- despesas ----
meses = pd.period_range("2025-01", "2025-12", freq="M")
desp = []
for m in meses:
    desp += [(f"{m}-01", "Filamento", round(rng.uniform(450, 900), 2)),
             (f"{m}-05", "Embalagem", round(rng.uniform(80, 200), 2)),
             (f"{m}-10", "Energia", round(rng.uniform(60, 120), 2)),
             (f"{m}-15", "Ferramentas/peças", round(rng.uniform(0, 150), 2))]
pd.DataFrame(desp, columns=["data", "categoria", "valor"]).to_csv(DATA / "despesas.csv", index=False)

# ---- anúncios (campanhas por produto/semana) ----
ads = []
for sem in pd.date_range("2025-01-06", "2025-12-29", freq="7D"):
    for sku in produtos.sku[:8]:
        gasto = round(rng.uniform(3, 40), 2)
        roas = max(0, rng.normal(11, 5))
        ads.append((sem.date(), sku, gasto, int(gasto * rng.uniform(40, 120)),
                    int(rng.uniform(0.01, 0.05) * gasto * 80), round(gasto * roas, 2)))
pd.DataFrame(ads, columns=["semana", "sku", "gasto", "impressoes", "cliques", "vendas_atribuidas"]
             ).to_csv(DATA / "ads.csv", index=False)

# ---- estoque de filamento no fornecedor (monitoramento a cada 3h, 10 dias) ----
ts = pd.date_range("2025-11-01", periods=80, freq="3h")
estoque = []
for cor in ["Rosa Bebê", "Azul Tiffany", "Lilás"]:
    q = int(rng.integers(0, 3))
    for t in ts:
        if rng.random() < .08:
            q = max(0, q + int(rng.integers(-2, 25)))
        estoque.append((t, cor, q))
pd.DataFrame(estoque, columns=["verificado_em", "cor", "qtd_disponivel"]
             ).to_csv(DATA / "estoque_fornecedor.csv", index=False)
print("Dados fictícios gerados em", DATA)
