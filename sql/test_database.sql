-- ============================================
-- TEST DATABASE
-- Progetto: sales_project
-- ============================================


-- ============================================
-- 1. INSERIMENTO DATI DI TEST
-- ============================================

-- Paese
INSERT INTO paesi (nome_paese, codice_iso)
VALUES ('Italia', 'ITA');


-- Regioni
INSERT INTO regioni (nome_regione, id_paese)
VALUES
    ('Veneto', 1),
    ('Lombardia', 1);


-- Prodotti
INSERT INTO prodotti (nome_prodotto, categoria, prezzo)
VALUES
    ('Laptop Pro 15', 'Computer', 1299.90),
    ('Mouse Wireless', 'Accessori', 29.90),
    ('Tastiera Meccanica', 'Accessori', 89.90);


-- Magazzini
INSERT INTO magazzini (nome_magazzino, citta, id_regione)
VALUES
    ('Magazzino Padova', 'Padova', 1),
    ('Magazzino Milano', 'Milano', 2);


-- Clienti
INSERT INTO clienti (
    nome,
    cognome,
    email,
    citta,
    id_regione
)
VALUES
    ('Mario', 'Rossi', 'mario.rossi@email.it', 'Padova', 1),
    ('Laura', 'Bianchi', 'laura.bianchi@email.it', 'Milano', 2);


-- Inventario
INSERT INTO inventario (
    id_magazzino,
    id_prodotto,
    scorta_minima,
    quantita
)
VALUES
    (1, 1, 5, 20),
    (1, 2, 10, 50),
    (1, 3, 5, 15),
    (2, 1, 5, 10),
    (2, 2, 10, 30),
    (2, 3, 5, 20);


-- Vendite
INSERT INTO vendite (
    id_cliente,
    id_prodotto,
    id_magazzino,
    data_vendita,
    quantita,
    prezzo_unitario
)
VALUES
    (1, 1, 1, '2026-10-05', 1, 1299.90),
    (1, 2, 1, '2026-10-05', 2, 29.90),
    (1, 3, 1, '2026-10-05', 1, 89.90);


-- ============================================
-- 2. SELECT DI VERIFICA
-- ============================================

SELECT * FROM paesi;

SELECT * FROM regioni;

SELECT * FROM prodotti;

SELECT * FROM magazzini;

SELECT * FROM clienti;

SELECT * FROM inventario;

SELECT * FROM vendite;


-- ============================================
-- 3. JOIN CLIENTI → REGIONI
-- ============================================

SELECT
    clienti.nome,
    clienti.cognome,
    clienti.citta,
    regioni.nome_regione
FROM clienti
JOIN regioni
    ON clienti.id_regione = regioni.id_regione;


-- ============================================
-- 4. JOIN CLIENTI → REGIONI → PAESI
-- ============================================

SELECT
    clienti.nome,
    clienti.cognome,
    clienti.citta,
    regioni.nome_regione,
    paesi.nome_paese
FROM clienti
JOIN regioni
    ON clienti.id_regione = regioni.id_regione
JOIN paesi
    ON regioni.id_paese = paesi.id_paese;


-- ============================================
-- 5. JOIN INVENTARIO → MAGAZZINI → PRODOTTI
-- ============================================

SELECT
    magazzini.nome_magazzino,
    prodotti.nome_prodotto,
    inventario.quantita,
    inventario.scorta_minima
FROM inventario
JOIN magazzini
    ON inventario.id_magazzino = magazzini.id_magazzino
JOIN prodotti
    ON inventario.id_prodotto = prodotti.id_prodotto
ORDER BY
    magazzini.nome_magazzino,
    prodotti.nome_prodotto;


-- ============================================
-- 6. JOIN VENDITE
-- ============================================

SELECT
    vendite.id_vendita,
    clienti.nome,
    clienti.cognome,
    prodotti.nome_prodotto,
    magazzini.nome_magazzino,
    vendite.data_vendita,
    vendite.quantita,
    vendite.prezzo_unitario
FROM vendite
JOIN clienti
    ON vendite.id_cliente = clienti.id_cliente
JOIN prodotti
    ON vendite.id_prodotto = prodotti.id_prodotto
JOIN magazzini
    ON vendite.id_magazzino = magazzini.id_magazzino
ORDER BY vendite.id_vendita;


-- ============================================
-- 7. CALCOLO DEL TOTALE DELLA RIGA
-- ============================================

SELECT
    vendite.id_vendita,
    clienti.nome,
    clienti.cognome,
    prodotti.nome_prodotto,
    vendite.quantita,
    vendite.prezzo_unitario,
    vendite.quantita * vendite.prezzo_unitario AS totale_riga
FROM vendite
JOIN clienti
    ON vendite.id_cliente = clienti.id_cliente
JOIN prodotti
    ON vendite.id_prodotto = prodotti.id_prodotto;
