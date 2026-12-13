"""Análise de campanhas de anúncios: ROAS, CTR e regra de parada (gasto sem retorno)."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
ads = pd.read_csv(DATA / "ads.csv", parse_dates=["semana"])
prod = pd.read_csv(DATA / "produtos.csv")

g = ads.groupby("sku").agg(gasto=("gasto", "sum"), vendas=("vendas_atribuidas", "sum"),
                           impressoes=("impressoes", "sum"), cliques=("cliques", "sum")).reset_index()
g["ROAS"] = g.vendas / g.gasto
g["CTR_%"] = g.cliques / g.impressoes * 100
g["ACOS_%"] = g.gasto / g.vendas * 100
ROAS_ALVO = 10  # meta ilustrativa
g["decisao"] = g.ROAS.apply(lambda r: "manter" if r >= ROAS_ALVO * 1.1 else ("revisar meta" if r >= ROAS_ALVO * .8 else "pausar/testar"))
g = g.merge(prod[["sku", "produto"]], on="sku").round(2)
g.to_csv(OUT / "ads_resumo.csv", index=False)

sem = ads.groupby("semana")[["gasto", "vendas_atribuidas"]].sum()
sem["ROAS_semanal"] = sem.vendas_atribuidas / sem.gasto
fig, ax = plt.subplots(figsize=(9, 3.8))
sem.ROAS_semanal.rolling(4).mean().plot(ax=ax); ax.axhline(ROAS_ALVO, color="r", ls="--", label="meta")
ax.set_title("ROAS semanal (média móvel 4 semanas, dados fictícios)"); ax.legend(); ax.grid(alpha=.3); ax.set_xlabel("")
fig.tight_layout(); fig.savefig(OUT / "ads_roas.png", dpi=130)
print(g[["produto", "gasto", "vendas", "ROAS", "CTR_%", "decisao"]].to_string(index=False))
