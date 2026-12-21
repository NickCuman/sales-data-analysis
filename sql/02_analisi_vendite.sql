-- =====================================================
-- SALES PROJECT
-- ANALISI COMMERCIALI

-- File: 02_analisi_vendite.sql

-- Descrizione:
-- Raccolta di query SQL per l'analisi delle vendite,
-- del fatturato, dei clienti, dei prodotti, delle categorie,
-- dei magazzini e della distribuzione geografica.
-- Database: PostgreSQL
-- Scopo: Analisi del fatturato e delle quantità vendute
-- =====================================================


-- 1. Fatturato complessivo
SELECT
    SUM(quantita * prezzo_unitario) AS fatturato_totale
FROM vendite;


-- 2. Quantità complessiva venduta
SELECT
    SUM(quantita) AS quantita_totale
FROM vendite;


-- 3. Fatturato e quantità vendute per anno
SELECT
    EXTRACT(YEAR FROM data_vendita) AS anno,
    SUM(quantita * prezzo_unitario) AS fatturato,
    SUM(quantita) AS quantita_totale_venduta
FROM vendite
GROUP BY anno
ORDER BY anno;


-- 4. Fatturato e quantità vendute per mese e anno
SELECT
	EXTRACT(MONTH FROM data_vendita) AS mese,
    EXTRACT(YEAR FROM data_vendita) AS anno,
    SUM(quantita * prezzo_unitario) AS fatturato,
    SUM(quantita) AS quantita_totale_venduta
FROM vendite
GROUP BY mese, anno
ORDER BY anno, mese;


-- 5. Prezzo medio effettivo per unità venduta, per anno
SELECT
    EXTRACT(YEAR FROM data_vendita) AS anno,
    ROUND(
        SUM(quantita * prezzo_unitario)
        / NULLIF(SUM(quantita), 0),
        2
    ) AS prezzo_medio_unitario
FROM vendite
GROUP BY EXTRACT(YEAR FROM data_vendita)
ORDER BY anno;


-- 6. Confronto del fatturato con l'anno precedente
WITH fatturato_annuale AS (
    SELECT
        EXTRACT(YEAR FROM data_vendita)::integer AS anno,
        SUM(quantita * prezzo_unitario) AS fatturato
    FROM vendite
    GROUP BY anno
),
confronto_annuale AS (
    SELECT
        anno,
        fatturato,
        LAG(fatturato) OVER (ORDER BY anno) AS fatturato_anno_precedente
    FROM fatturato_annuale
)
SELECT
    anno,
    fatturato,
    fatturato_anno_precedente,
    ROUND(
        fatturato - fatturato_anno_precedente,
        2
    ) AS variazione_assoluta,
    ROUND(
        (
            (fatturato - fatturato_anno_precedente)
            / NULLIF(fatturato_anno_precedente, 0)
        ) * 100,
        2
    ) AS variazione_percentuale
FROM confronto_annuale
ORDER BY anno;


-- 7. Confronto del fatturato con il mese precedente
WITH fatturato_mensile AS (
    SELECT
        EXTRACT(YEAR FROM data_vendita)::integer AS anno,
        EXTRACT(MONTH FROM data_vendita)::integer AS mese,
        SUM(quantita * prezzo_unitario) AS fatturato
    FROM vendite
    GROUP BY
        EXTRACT(YEAR FROM data_vendita),
        EXTRACT(MONTH FROM data_vendita)
),
confronto_mensile AS (
    SELECT
        anno,
        mese,
        fatturato,
        LAG(fatturato) OVER (
            ORDER BY anno, mese
        ) AS fatturato_mese_precedente
    FROM fatturato_mensile
)
SELECT
    anno,
    mese,
    fatturato,
    fatturato_mese_precedente,
    ROUND(
        fatturato - fatturato_mese_precedente,
        2
    ) AS variazione_assoluta,
    ROUND(
        (
            (fatturato - fatturato_mese_precedente)
            / NULLIF(fatturato_mese_precedente, 0)
        ) * 100,
        2
    ) AS variazione_percentuale
FROM confronto_mensile
ORDER BY anno, mese;


-- 8. Classifica dei mesi per fatturato
SELECT
    EXTRACT(YEAR FROM data_vendita)::integer AS anno,
    EXTRACT(MONTH FROM data_vendita)::integer AS mese,
    SUM(quantita * prezzo_unitario) AS fatturato,
    SUM(quantita) AS quantita_totale_venduta,
    RANK() OVER (
        ORDER BY SUM(quantita * prezzo_unitario) DESC
    ) AS posizione
FROM vendite
GROUP BY
    EXTRACT(YEAR FROM data_vendita),
    EXTRACT(MONTH FROM data_vendita)
ORDER BY fatturato DESC;


-- 9. Classifica dei prodotti per fatturato
SELECT
    p.id_prodotto,
    p.nome_prodotto,
    p.categoria,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato,
    SUM(v.quantita) AS quantita_venduta,
    RANK() OVER (
        ORDER BY SUM(v.quantita * v.prezzo_unitario) DESC
    ) AS posizione
FROM vendite AS v
JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto
GROUP BY
    p.id_prodotto,
    p.nome_prodotto,
    p.categoria
ORDER BY fatturato DESC;


-- 10. Analisi delle vendite per categoria
SELECT
    p.categoria,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato,
    SUM(v.quantita) AS quantita_venduta,
    COUNT(DISTINCT v.id_vendita) AS numero_vendite,
    RANK() OVER (
        ORDER BY SUM(v.quantita * v.prezzo_unitario) DESC
    ) AS posizione
FROM vendite AS v
JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto
GROUP BY p.categoria
ORDER BY fatturato DESC;


-- 11. Quantità venduta per categoria
SELECT
    p.categoria,
    SUM(v.quantita) AS quantita_venduta,
    COUNT(DISTINCT v.id_vendita) AS numero_vendite,
    RANK() OVER (
        ORDER BY SUM(v.quantita) DESC
    ) AS posizione
FROM vendite AS v
JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto
GROUP BY p.categoria
ORDER BY quantita_venduta DESC;


-- 12. Fatturato per Paese
SELECT
    p.nome_paese,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato,
    SUM(v.quantita) AS quantita_venduta,
    COUNT(*) AS numero_vendite,
    RANK() OVER (
        ORDER BY SUM(v.quantita * v.prezzo_unitario) DESC
    ) AS posizione
FROM vendite AS v
JOIN clienti AS c
    ON v.id_cliente = c.id_cliente
JOIN regioni AS r
    ON c.id_regione = r.id_regione
JOIN paesi AS p
    ON r.id_paese = p.id_paese
GROUP BY
    p.id_paese,
    p.nome_paese
ORDER BY fatturato DESC;



-- 13. Fatturato per cliente
SELECT
    c.id_cliente,
    c.nome,
    c.cognome,
    c.email,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato_cliente,
    SUM(v.quantita) AS quantita_totale_acquistata,
    COUNT(*) AS numero_vendite,
    RANK() OVER (
        ORDER BY SUM(v.quantita * v.prezzo_unitario) DESC
    ) AS posizione
FROM vendite AS v
JOIN clienti AS c
    ON v.id_cliente = c.id_cliente
GROUP BY
    c.id_cliente,
    c.nome,
    c.cognome,
    c.email
ORDER BY fatturato_cliente DESC;


-- 14. Fatturato per magazzino
SELECT
    m.id_magazzino,
    m.nome_magazzino,
    m.citta,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato_magazzino,
    SUM(v.quantita) AS quantita_totale_venduta,
    COUNT(*) AS numero_vendite,
    RANK() OVER (
        ORDER BY SUM(v.quantita * v.prezzo_unitario) DESC
    ) AS posizione
FROM vendite AS v
JOIN magazzini AS m
    ON v.id_magazzino = m.id_magazzino
GROUP BY
    m.id_magazzino,
    m.nome_magazzino,
    m.citta
ORDER BY fatturato_magazzino DESC;


-- 15. Prezzo medio effettivo per categoria
SELECT
    p.categoria,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato_categoria,
    SUM(v.quantita) AS quantita_totale_venduta,
    ROUND(
        SUM(v.quantita * v.prezzo_unitario) /
        NULLIF(SUM(v.quantita), 0),
        2
    ) AS prezzo_medio_effettivo
FROM vendite AS v
JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto
GROUP BY
    p.categoria
ORDER BY prezzo_medio_effettivo DESC;


-- 16. Fatturato per Paese e categoria
SELECT
    pa.nome_paese,
    p.categoria,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato,
    SUM(v.quantita) AS quantita_totale_venduta,
    COUNT(*) AS numero_vendite
FROM vendite AS v
JOIN clienti AS c
    ON v.id_cliente = c.id_cliente
JOIN regioni AS r
    ON c.id_regione = r.id_regione
JOIN paesi AS pa
    ON r.id_paese = pa.id_paese
JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto
GROUP BY
    pa.nome_paese,
    p.categoria
ORDER BY
    pa.nome_paese,
    fatturato DESC;


-- 17. Fatturato per cliente e anno
SELECT
    c.id_cliente,
    c.nome,
    c.cognome,
    EXTRACT(YEAR FROM v.data_vendita) AS anno,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato_cliente,
    SUM(v.quantita) AS quantita_totale_acquistata,
    COUNT(*) AS numero_vendite
FROM vendite AS v
JOIN clienti AS c
    ON v.id_cliente = c.id_cliente
GROUP BY
    c.id_cliente,
    c.nome,
    c.cognome,
    EXTRACT(YEAR FROM v.data_vendita)
ORDER BY
    c.id_cliente,
    anno;


-- 18. Analisi del margine per prodotto
SELECT
    p.id_prodotto,
    p.nome_prodotto,
    p.categoria,

    SUM(v.quantita * v.prezzo_unitario) AS fatturato,

    SUM(v.quantita * p.costo_unitario) AS costo_totale,

    SUM(
        v.quantita * (v.prezzo_unitario - p.costo_unitario)
    ) AS margine_totale,

    ROUND(
        SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario))
        / NULLIF(SUM(v.quantita * v.prezzo_unitario), 0) * 100,
        2
    ) AS margine_percentuale,

    SUM(v.quantita) AS quantita_venduta,

    RANK() OVER (
        ORDER BY
            SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario)) DESC
    ) AS posizione

FROM vendite AS v

JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto

GROUP BY
    p.id_prodotto,
    p.nome_prodotto,
    p.categoria

ORDER BY margine_totale DESC;


-- 19. Analisi del margine per categoria
SELECT
    p.categoria,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato_categoria,
    SUM(v.quantita * p.costo_unitario) AS costo_totale,
    SUM(
        v.quantita * (v.prezzo_unitario - p.costo_unitario)
    ) AS margine_totale,
    ROUND(
        SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario))
        / NULLIF(SUM(v.quantita * v.prezzo_unitario), 0) * 100,
        2
    ) AS margine_percentuale,
    SUM(v.quantita) AS quantita_venduta,
    COUNT(*) AS numero_vendite,
    RANK() OVER (
        ORDER BY
            SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario)) DESC
    ) AS posizione

FROM vendite AS v

JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto

GROUP BY
    p.categoria

ORDER BY margine_totale DESC;


-- 20. Analisi del margine per Paese
SELECT
    pa.id_paese,
    pa.nome_paese,
    SUM(v.quantita * v.prezzo_unitario) AS fatturato,
    SUM(v.quantita * p.costo_unitario) AS costo_totale,
    SUM(
        v.quantita * (v.prezzo_unitario - p.costo_unitario)
    ) AS margine_totale,
    ROUND(
        SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario))
        / NULLIF(SUM(v.quantita * v.prezzo_unitario), 0) * 100,
        2
    ) AS margine_percentuale,

    SUM(v.quantita) AS quantita_venduta,
    COUNT(*) AS numero_vendite,
    RANK() OVER (
        ORDER BY
            SUM(v.quantita * (v.prezzo_unitario - p.costo_unitario)) DESC
    ) AS posizione

FROM vendite AS v

JOIN clienti AS c
    ON v.id_cliente = c.id_cliente

JOIN regioni AS r
    ON c.id_regione = r.id_regione

JOIN paesi AS pa
    ON r.id_paese = pa.id_paese

JOIN prodotti AS p
    ON v.id_prodotto = p.id_prodotto

GROUP BY
    pa.id_paese,
    pa.nome_paese

ORDER BY margine_totale DESC;


-- ============================================================
-- 21. CONFRONTO FATTURATO ANNUALE E VARIAZIONE YEAR OVER YEAR
-- ============================================================
WITH revenue_annual AS (
    SELECT
        EXTRACT(YEAR FROM data_vendita)::INTEGER AS anno,
        SUM(quantita * prezzo_unitario) AS revenue
    FROM vendite
    WHERE data_vendita >= DATE '2024-01-01'
      AND data_vendita < DATE '2026-01-01'
    GROUP BY EXTRACT(YEAR FROM data_vendita)
),

revenue_comparison AS (
    SELECT
        anno,
        revenue,

        LAG(revenue) OVER (
            ORDER BY anno
        ) AS revenue_py

    FROM revenue_annual
)

SELECT
    anno,
    revenue,
    revenue_py,

    revenue - revenue_py AS revenue_yoy,

    ROUND(
        100.0 * (revenue - revenue_py)
        / NULLIF(revenue_py, 0),
        2
    ) AS revenue_yoy_pct

FROM revenue_comparison
ORDER BY anno;

-- OBIETTIVO:
-- Analizzare l'andamento del fatturato annuale e confrontare
-- ogni anno con il precedente, calcolando la variazione
-- assoluta e percentuale (Year over Year).
--
-- LOGICA:
-- 1. revenue_annual:
--    Calcola il fatturato totale per ciascun anno.
--
-- 2. revenue_comparison:
--    Utilizza la funzione finestra LAG() per recuperare
--    il fatturato dell'anno precedente.
--
-- 3. SELECT finale:
--    Calcola:
--    - Revenue: fatturato dell'anno corrente.
--    - Revenue PY: fatturato dell'anno precedente.
--    - Revenue YoY: variazione assoluta del fatturato.
--    - Revenue YoY %: variazione percentuale del fatturato.
--
-- FUNZIONI E TECNICHE SQL UTILIZZATE:
-- - CTE (WITH)
-- - EXTRACT()
-- - SUM()
-- - LAG() OVER (ORDER BY)
-- - NULLIF()
-- - ROUND()
-- - Operazioni aritmetiche
--
-- FORMULE:
-- Revenue YoY = Revenue - Revenue PY
--
-- Revenue YoY % =
-- (Revenue - Revenue PY) / Revenue PY * 100
--
-- NOTE:
-- NULLIF() evita una divisione per zero nel caso in cui
-- il fatturato dell'anno precedente sia pari a zero.
--
-- La query è stata utilizzata anche per verificare
-- la coerenza dei risultati delle misure DAX in Power BI:
-- Revenue, Revenue PY, Revenue YoY e Revenue YoY %.
--
-- Il periodo temporale analizzato può essere modificato
-- intervenendo sulle date nella clausola WHERE.
--
-- RISULTATO:
-- Una tabella riepilogativa con il fatturato annuale
-- e il relativo confronto con l'anno precedente.
--
-- ============================================================


-- numero 6 BIS --
WITH anni AS (
    SELECT
        EXTRACT(YEAR FROM data_vendita)::integer AS anno,
        SUM(quantita * prezzo_unitario) AS fatturato
    FROM vendite
    GROUP BY EXTRACT(YEAR FROM data_vendita)
),
confronto_annuale AS (
    SELECT
        anno,
        fatturato,
        LAG(anno) OVER (ORDER BY anno) AS anno_precedente,
        LAG(fatturato) OVER (ORDER BY anno) AS fatturato_anno_precedente
    FROM anni
)
SELECT
    anno,
    fatturato,
    CASE
        WHEN anno_precedente = anno - 1
        THEN fatturato_anno_precedente
    END AS fatturato_anno_precedente,
    ROUND(
        fatturato -
        CASE WHEN anno_precedente = anno - 1
             THEN fatturato_anno_precedente END,
        2
    ) AS variazione_assoluta,
    ROUND(
        (
            (fatturato - CASE WHEN anno_precedente = anno - 1
                              THEN fatturato_anno_precedente END)
            / NULLIF(
                CASE WHEN anno_precedente = anno - 1
                     THEN fatturato_anno_precedente END,
                0
            )
        ) * 100,
        2
    ) AS variazione_percentuale
FROM confronto_annuale
ORDER BY anno;