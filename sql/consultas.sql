-- 1. Receita e ticket médio por canal
SELECT canal, COUNT(DISTINCT pedido) AS pedidos, SUM(qtd*preco_unit) AS receita,
       SUM(qtd*preco_unit)/COUNT(DISTINCT pedido) AS ticket_medio
FROM vendas GROUP BY canal ORDER BY receita DESC;

-- 2. Top 5 produtos por margem bruta
SELECT p.produto, SUM(v.qtd) AS unidades, SUM(v.qtd*(v.preco_unit-p.custo_unit)) AS margem_bruta,
       ROUND(100.0*SUM(v.qtd*(v.preco_unit-p.custo_unit))/SUM(v.qtd*v.preco_unit),1) AS margem_pct
FROM vendas v JOIN produtos p ON p.sku = v.sku
GROUP BY p.produto ORDER BY margem_bruta DESC LIMIT 5;

-- 3. Receita mensal e crescimento sobre o mês anterior
WITH m AS (SELECT substr(data,1,7) AS mes, SUM(qtd*preco_unit) AS receita FROM vendas GROUP BY 1)
SELECT mes, receita, ROUND(100.0*(receita-LAG(receita) OVER (ORDER BY mes))/LAG(receita) OVER (ORDER BY mes),1) AS crescimento_pct
FROM m ORDER BY mes;

-- 4. ROAS por produto (anúncios) com gasto acumulado
SELECT p.produto, ROUND(SUM(a.gasto),2) AS gasto, ROUND(SUM(a.vendas_atribuidas)/SUM(a.gasto),2) AS roas
FROM ads a JOIN produtos p ON p.sku = a.sku GROUP BY p.produto ORDER BY roas DESC
