"""Calculadora de preço mínimo por marketplace (taxas parametrizadas e FICTÍCIAS/ilustrativas).
Mostra a lógica: preço = (custo + fixo) / (1 - comissão - ads - afiliado - margem)."""
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent.parent / "outputs"

# faixas (limite_superior, comissão, taxa_fixa) – valores ilustrativos
TAXAS = {
    "Shopee": [(79.99, .20, 4.5), (99.99, .14, 16.0), (float("inf"), .14, 20.0)],
    "TikTok Shop": [(49.99, .10, 4.0), (float("inf"), .06, 6.0)],
}
ADS, AFILIADO, MARGEM = 0.05, 0.05, 0.20

def preco_minimo(custo, canal):
    for lim, com, fixo in TAXAS[canal]:
        p = (custo + fixo) / (1 - com - ADS - AFILIADO - MARGEM)
        if p <= lim:
            return round(p, 2), com, fixo
    return round(p, 2), com, fixo

if __name__ == "__main__":
    prod = pd.read_csv(DATA / "produtos.csv")
    rows = []
    for _, r in prod.iterrows():
        for canal in TAXAS:
            p, com, fixo = preco_minimo(r.custo_unit, canal)
            rows.append((r.sku, r.produto, canal, r.custo_unit, p, r.preco_base,
                         "OK" if r.preco_base >= p else "ABAIXO DA MARGEM"))
    df = pd.DataFrame(rows, columns=["sku", "produto", "canal", "custo", "preco_minimo", "preco_atual", "status"])
    OUT.mkdir(exist_ok=True)
    df.to_csv(OUT / "precificacao.csv", index=False)
    print(df.to_string(index=False))
