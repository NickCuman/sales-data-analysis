-- =====================================================
-- SALES PROJECT
-- File: 01_verifica_dati.sql
-- Scopo: verifiche iniziali del database
-- =====================================================


-- 1. Conteggio clienti
SELECT COUNT(*) AS numero_clienti
FROM clienti;


-- 2. Conteggio prodotti
SELECT COUNT(*) AS numero_prodotti
FROM prodotti;


-- 3. Conteggio magazzini
SELECT COUNT(*) AS numero_magazzini
FROM magazzini;


-- 4. Conteggio vendite
SELECT COUNT(*) AS numero_vendite
FROM vendite;


-- 5. Conteggio righe inventario
SELECT COUNT(*) AS numero_righe_inventario
FROM inventario;


-- 6. Controllo quantità nulle o negative
SELECT
    COUNT(*) AS righe_inventario,
    COUNT(*) FILTER (
        WHERE quantita = 0
    ) AS righe_a_zero,
    COUNT(*) FILTER (
        WHERE quantita < 0
    ) AS righe_negative
FROM inventario;


-- 7. Inventario senza prodotto corrispondente
SELECT COUNT(*) AS righe_senza_prodotto
FROM inventario AS i
LEFT JOIN prodotti AS p
    ON i.id_prodotto = p.id_prodotto
WHERE p.id_prodotto IS NULL;


-- 8. Inventario senza magazzino corrispondente
SELECT COUNT(*) AS righe_senza_magazzino
FROM inventario AS i
LEFT JOIN magazzini AS m
    ON i.id_magazzino = m.id_magazzino
WHERE m.id_magazzino IS NULL;


-- 9. Intervallo temporale delle vendite
-- Verifica la prima e l'ultima data registrata
-- e il numero complessivo di vendite.

SELECT
    MIN(data_vendita) AS prima_vendita,
    MAX(data_vendita) AS ultima_vendita,
    COUNT(*) AS numero_vendite
FROM vendite;


-- 10. Distribuzione dei clienti per Paese
-- Il collegamento geografico passa attraverso regioni.

SELECT
    p.nome_paese,
    COUNT(c.id_cliente) AS numero_clienti
FROM paesi AS p
JOIN regioni AS r
    ON p.id_paese = r.id_paese
JOIN clienti AS c
    ON r.id_regione = c.id_regione
GROUP BY
    p.id_paese,
    p.nome_paese
ORDER BY
    numero_clienti DESC,
    p.nome_paese ASC;