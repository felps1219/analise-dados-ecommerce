"""Tratamento das vendas, curva ABC e tendência mensal."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# --- carga e tratamento ---
v = pd.read_csv(DATA / "vendas.csv", parse_dates=["data"])
p = pd.read_csv(DATA / "produtos.csv")
d = pd.read_csv(DATA / "despesas.csv", parse_dates=["data"])
v = v.drop_duplicates("pedido").dropna()
v = v[(v.qtd > 0) & (v.preco_unit > 0)]
df = v.merge(p[["sku", "produto", "custo_unit"]], on="sku", how="left")
df["receita"] = df.qtd * df.preco_unit
df["custo"] = df.qtd * df.custo_unit
df["mes"] = df.data.dt.to_period("M")

# --- tendência mensal ---
mensal = df.groupby("mes").agg(pedidos=("pedido", "nunique"), receita=("receita", "sum"), custo=("custo", "sum"))
desp = d.assign(mes=d.data.dt.to_period("M")).groupby("mes").valor.sum()
mensal["despesas"] = desp
mensal["lucro_aprox"] = mensal.receita - mensal.custo - mensal.despesas
mensal["var_receita_%"] = (mensal.receita.pct_change() * 100).round(1)
mensal.round(2).to_csv(OUT / "tendencia_mensal.csv")

# --- curva ABC ---
abc = df.groupby(["sku", "produto"]).receita.sum().sort_values(ascending=False).reset_index()
abc["%"] = abc.receita / abc.receita.sum() * 100
abc["%_acum"] = abc["%"].cumsum()
abc["classe"] = pd.cut(abc["%_acum"], [0, 80, 95, 101], labels=list("ABC"), right=False)
abc.round(2).to_csv(OUT / "curva_abc.csv", index=False)

# --- por canal ---
canal = df.groupby("canal").agg(pedidos=("pedido", "nunique"), receita=("receita", "sum"))
canal["ticket_medio"] = canal.receita / canal.pedidos
canal.round(2).to_csv(OUT / "por_canal.csv")

# --- gráficos ---
fig, ax = plt.subplots(figsize=(9, 4))
mensal.receita.plot(ax=ax, marker="o", label="Receita")
mensal.lucro_aprox.plot(ax=ax, marker="o", label="Lucro aproximado")
ax.set_title("Receita e lucro aproximado por mês (dados fictícios)"); ax.set_xlabel(""); ax.legend(); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(OUT / "tendencia_mensal.png", dpi=130)

fig, ax = plt.subplots(figsize=(9, 4.5))
cores = abc.classe.map({"A": "#2a7de1", "B": "#f0a030", "C": "#bbbbbb"}).astype(str)
ax.bar(abc.produto, abc.receita, color=cores)
ax2 = ax.twinx(); ax2.plot(abc.produto, abc["%_acum"], color="k", marker="o"); ax2.set_ylim(0, 105)
ax.set_title("Curva ABC por receita (A azul, B laranja, C cinza)")
plt.setp(ax.get_xticklabels(), rotation=45, ha="right"); fig.tight_layout(); fig.savefig(OUT / "curva_abc.png", dpi=130)
print(mensal.round(1)); print(abc.round(1))
