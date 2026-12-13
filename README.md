# Análise de Dados para E-commerce (Shopee e TikTok Shop)

Portfólio de projetos de dados e automação que desenvolvi para a **FELEN 3D**, meu negócio de produtos impressos em 3D vendidos em marketplaces desde 2020.

> **Todos os dados deste repositório são fictícios**, gerados por script com semente fixa. Eles reproduzem apenas a *estrutura* e a *lógica* dos dados reais (pedidos, produtos, despesas, anúncios e estoque). Nada aqui contém informações reais de clientes, vendas ou da empresa.

## Contexto

Vendo cerca de 6 a 7 pedidos por dia em dois marketplaces. Para decidir preço, anúncio e produção com base em números, e não em intuição, construí ferramentas em Python (um sistema desktop de precificação e vendas, análises de anúncios e de conta e monitoramento de estoque de fornecedor). Este repositório mostra essa lógica de forma reproduzível.

## O que cada projeto resolve

| Projeto | Pergunta de negócio | Técnicas | Script |
|---|---|---|---|
| Precificação por marketplace | Qual o menor preço que ainda garante a margem, considerando comissão por faixa, taxa fixa, anúncios e afiliados? | Regras por faixa de preço, fórmula de preço mínimo, validação do preço atual | `src/precificacao.py` |
| Análise de vendas | Como a receita evolui e quais produtos sustentam o faturamento? | Limpeza (duplicados, nulos, valores inválidos), *merge*, agregações, **curva ABC**, tendência e variação mensal | `src/analise_vendas.py` |
| Análise de anúncios | Qual campanha vale o gasto? Quando pausar? | ROAS, CTR, ACOS, média móvel, regra de decisão (manter / revisar meta / pausar) | `src/analise_ads.py` |
| Monitor de estoque do fornecedor | Quando um filamento sem estoque volta a ser vendido? | Série temporal, comparação com leitura anterior (`shift`), alertas | `src/monitor_estoque.py` |
| Consultas SQL | Receita por canal, margem por produto, crescimento mensal, ROAS | `JOIN`, `GROUP BY`, CTE, janela (`LAG`) em SQLite | `sql/consultas.sql` |

## Resultados de exemplo (dados fictícios)

**Tendência mensal**: receita e lucro aproximado, com picos sazonais em maio, novembro e dezembro.

![Tendência mensal](outputs/tendencia_mensal.png)

**Curva ABC**: poucos produtos concentram a maior parte da receita. Neste conjunto, 7 SKUs (classe A) respondem por cerca de 78% do faturamento.

![Curva ABC](outputs/curva_abc.png)

**ROAS semanal dos anúncios** contra a meta definida.

![ROAS](outputs/ads_roas.png)

Tabelas geradas em `outputs/`: `tendencia_mensal.csv`, `curva_abc.csv`, `por_canal.csv`, `ads_resumo.csv`, `precificacao.csv`, `alertas_estoque.csv`.

## Decisões que esse tipo de análise sustenta

- Priorizar produção e estoque dos itens da classe A e revisar os da classe C.
- Ajustar a meta de ROAS campanha a campanha, em vez de uma meta única para todas.
- Identificar produtos abaixo da margem desejada em cada canal antes de entrar em promoções.
- Comprar insumo no momento em que o fornecedor volta a ter estoque.

## Estrutura

```
.
├── data/        # CSVs fictícios (vendas, produtos, despesas, ads, estoque)
├── src/         # scripts em Python
├── sql/         # consultas SQL
├── outputs/     # tabelas e gráficos gerados
└── requirements.txt
```

## Como executar

```bash
pip install -r requirements.txt
python src/gerar_dados.py      # gera os dados fictícios em data/
python src/precificacao.py
python src/analise_vendas.py
python src/analise_ads.py
python src/monitor_estoque.py
python src/sql_consultas.py    # roda sql/consultas.sql em SQLite
```

## Tecnologias

Python (pandas, matplotlib), SQL (SQLite), CSV/planilhas, Linux e automação de rotinas.

## Sobre mim

Felipe Costa, Bacharel em Ciência da Computação (UNINOVE), São Paulo/SP, em busca da primeira oportunidade como Analista de Dados Júnior.
[LinkedIn](https://www.linkedin.com/in/felipe-costa-14b1b0142)
