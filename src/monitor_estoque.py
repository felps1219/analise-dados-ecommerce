"""Simulação do monitor de estoque do fornecedor: lê o histórico de verificações (a cada 3h)
e emite alertas quando uma cor volta ao estoque (qtd 0 -> >0). Em produção a leitura vinha de uma
página do fornecedor; aqui usa um CSV fictício."""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
e = pd.read_csv(ROOT / "data" / "estoque_fornecedor.csv", parse_dates=["verificado_em"]).sort_values(["cor", "verificado_em"])
e["anterior"] = e.groupby("cor").qtd_disponivel.shift()
alertas = e[(e.anterior == 0) & (e.qtd_disponivel > 0)]
alertas = alertas.assign(mensagem=lambda x: "ALERTA: " + x.cor + " voltou ao estoque (" + x.qtd_disponivel.astype(str) + " un.)")
alertas[["verificado_em", "cor", "qtd_disponivel", "mensagem"]].to_csv(ROOT / "outputs" / "alertas_estoque.csv", index=False)
print(alertas.mensagem.to_string(index=False) if len(alertas) else "Nenhum alerta no período.")
