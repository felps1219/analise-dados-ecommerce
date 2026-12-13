"""Carrega os CSVs em SQLite e executa as consultas de sql/consultas.sql."""
import sqlite3, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
con = sqlite3.connect(":memory:")
for t in ["vendas", "produtos", "despesas", "ads"]:
    pd.read_csv(ROOT / "data" / f"{t}.csv").to_sql(t, con, index=False)
texto = (ROOT / "sql" / "consultas.sql").read_text(encoding="utf-8")
for bloco in [b.strip() for b in texto.split(";") if b.strip()]:
    titulo = bloco.splitlines()[0].lstrip("- ").strip()
    print(f"\n### {titulo}")
    print(pd.read_sql(bloco, con).round(2).to_string(index=False))
