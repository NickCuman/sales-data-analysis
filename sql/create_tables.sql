CREATE TABLE paesi (
    id_paese INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_paese VARCHAR(100) NOT NULL,
    codice_iso CHAR(3) NOT NULL,

    CONSTRAINT pk_paesi
        PRIMARY KEY (id_paese),

    CONSTRAINT uq_paesi_nome
        UNIQUE (nome_paese),

    CONSTRAINT uq_paesi_iso
        UNIQUE (codice_iso)
);

CREATE TABLE regioni (
    id_regione INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_regione VARCHAR(100) NOT NULL,
    id_paese INTEGER NOT NULL,

    CONSTRAINT pk_regioni
        PRIMARY KEY (id_regione),

    CONSTRAINT uq_regioni_nome_paese
        UNIQUE (nome_regione, id_paese),

    CONSTRAINT fk_regioni_paesi
        FOREIGN KEY (id_paese)
        REFERENCES paesi(id_paese)
);

CREATE TABLE clienti (
    id_cliente INTEGER GENERATED ALWAYS AS IDENTITY,
    nome VARCHAR(100) NOT NULL,
    cognome VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    citta VARCHAR(100) NOT NULL,
    id_regione INTEGER NOT NULL,

    CONSTRAINT pk_clienti
        PRIMARY KEY (id_cliente),

    CONSTRAINT uq_clienti_email
        UNIQUE (email),

    CONSTRAINT fk_clienti_regioni
        FOREIGN KEY (id_regione)
        REFERENCES regioni(id_regione)
);

CREATE TABLE prodotti (
    id_prodotto INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_prodotto VARCHAR(150) NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    prezzo NUMERIC(10, 2) NOT NULL,
    costo_unitario NUMERIC(10,2) NOT NULL,

    CONSTRAINT pk_prodotti
        PRIMARY KEY (id_prodotto),

    CONSTRAINT uq_prodotti_nome
        UNIQUE (nome_prodotto),

    CONSTRAINT ck_prodotti_prezzo
        CHECK (prezzo >= 0),

    CONSTRAINT ck_costo_unitario
        CHECK (costo_unitario >= 0)
);

CREATE TABLE magazzini (
    id_magazzino INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_magazzino VARCHAR(100) NOT NULL,
    citta VARCHAR(100) NOT NULL,
    id_regione INTEGER NOT NULL,

    CONSTRAINT pk_magazzini
        PRIMARY KEY (id_magazzino),

    CONSTRAINT uq_magazzini_nome
        UNIQUE (nome_magazzino),

    CONSTRAINT fk_magazzini_regioni
        FOREIGN KEY (id_regione)
        REFERENCES regioni(id_regione)
);

CREATE TABLE vendite (
    id_vendita INTEGER GENERATED ALWAYS AS IDENTITY,
    id_cliente INTEGER NOT NULL,
    id_prodotto INTEGER NOT NULL,
    id_magazzino INTEGER NOT NULL,
    data_vendita DATE NOT NULL,
    quantita INTEGER NOT NULL,
    prezzo_unitario NUMERIC(10, 2) NOT NULL,

    CONSTRAINT pk_vendite
        PRIMARY KEY (id_vendita),

    CONSTRAINT fk_vendite_clienti
        FOREIGN KEY (id_cliente)
        REFERENCES clienti(id_cliente),

    CONSTRAINT fk_vendite_prodotti
        FOREIGN KEY (id_prodotto)
        REFERENCES prodotti(id_prodotto),

    CONSTRAINT fk_vendite_magazzini
        FOREIGN KEY (id_magazzino)
        REFERENCES magazzini(id_magazzino),

    CONSTRAINT ck_vendite_quantita
        CHECK (quantita > 0),

    CONSTRAINT ck_vendite_prezzo
        CHECK (prezzo_unitario >= 0)
);


CREATE TABLE inventario (
    id_magazzino INTEGER NOT NULL,
    id_prodotto INTEGER NOT NULL,
    scorta_minima INTEGER NOT NULL DEFAULT 0,
    quantita INTEGER NOT NULL,

    CONSTRAINT pk_inventario
        PRIMARY KEY (id_magazzino, id_prodotto),

    CONSTRAINT fk_inventario_magazzini
        FOREIGN KEY (id_magazzino)
        REFERENCES magazzini(id_magazzino),

    CONSTRAINT fk_inventario_prodotti
        FOREIGN KEY (id_prodotto)
        REFERENCES prodotti(id_prodotto),

    CONSTRAINT ck_inventario_quantita
        CHECK (quantita >= 0),

    CONSTRAINT ck_inventario_scorta_minima
        CHECK (scorta_minima >= 0)
);