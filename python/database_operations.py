import math

def insert_countries(cursor, chosen_country, countries):
    country_ids = {}    # dizionario vuoto

    for codice_iso in chosen_country:
        country_name = countries[codice_iso]

        cursor.execute("""
            INSERT INTO paesi (nome_paese, codice_iso)
            VALUES (%s, %s)
            RETURNING id_paese;
        """, (country_name, codice_iso))

        id_paese = cursor.fetchone()[0]
        country_ids[codice_iso] = id_paese

    return country_ids

def insert_regions(cursor, regions, country_ids):
    region_ids = {}

    for codice_iso in regions:
        country_id = country_ids[codice_iso]

        if codice_iso not in region_ids:
            region_ids[codice_iso] = {}

        for region_name in regions[codice_iso]:

            cursor.execute("""
                INSERT INTO regioni (nome_regione, id_paese)
                VALUES (%s, %s)
                RETURNING id_regione;
            """, (region_name, country_id))

            id_regione = cursor.fetchone()[0]

            region_ids[codice_iso][region_name] = id_regione

    return region_ids


def insert_products(cursor, products):
    product_ids = {}

    for product in products:
        product_name = product[0]
        category = product[1]
        price = product[2]
        unit_cost = product[3]

        cursor.execute("""
            INSERT INTO prodotti (
                nome_prodotto,
                categoria,
                prezzo,
                costo_unitario
            )
            VALUES (%s, %s, %s, %s)
            RETURNING id_prodotto;
        """, (
            product_name,
            category,
            price,
            unit_cost
        ))

        id_prodotto = cursor.fetchone()[0]
        product_ids[product_name] = id_prodotto

    return product_ids


def insert_magazzini(cursor, warehouses):
    warehouse_ids = {}

    for warehouse in warehouses:
        warehouse_name = warehouse[0]
        city = warehouse[1]
        country_code = warehouse[2]
        region_name = warehouse[3]

        cursor.execute("""
            SELECT r.id_regione
            FROM regioni r
            JOIN paesi p
                ON r.id_paese = p.id_paese
            WHERE p.codice_iso = %s
              AND r.nome_regione = %s;
        """, (country_code, region_name))

        risultato = cursor.fetchone()

        if risultato is None:
            raise ValueError(
                f"Regione non trovata: {region_name} ({country_code})"
            )

        id_regione = risultato[0]

        cursor.execute("""
            INSERT INTO magazzini (
                nome_magazzino,
                citta,
                id_regione
            )
            VALUES (%s, %s, %s)
            RETURNING id_magazzino;
        """, (warehouse_name, city, id_regione))

        id_magazzino = cursor.fetchone()[0]

        warehouse_ids[warehouse_name] = id_magazzino

    return warehouse_ids

def insert_inventory(cursor, inventory, warehouse_ids, product_ids):
    for item in inventory:
        warehouse_name = item[0]
        product_name = item[1]
        scorta_minima = item[2]
        quantita = item[3]

        id_magazzino = warehouse_ids[warehouse_name]
        id_prodotto = product_ids[product_name]

        cursor.execute("""
            INSERT INTO inventario (
                id_magazzino,
                id_prodotto,
                scorta_minima,
                quantita
            )
            VALUES (%s, %s, %s, %s);
        """, (
            id_magazzino,
            id_prodotto,
            scorta_minima,
            quantita
        ))

# funzione per inserire i clienti
def insert_customers(cursor, customers):
    customer_ids = {}   #creo dizionario vuoto

    for customer in customers:  #recupero le info di ogni cliente
        first_name = customer[0]
        last_name = customer[1]
        email = customer[2]
        city = customer[3]
        country_code = customer[4]
        region = customer[5]

        # eseguo la query per trovare
        cursor.execute("""
            SELECT r.id_regione
            FROM regioni AS r
            JOIN paesi AS p
                ON r.id_paese = p.id_paese
            WHERE p.codice_iso = %s
              AND r.nome_regione = %s;
        """, (country_code, region))

        result = cursor.fetchone()

        if result is None:
            raise ValueError(
                f"Regione non trovata: {region}, {country_code}"
            )

        id_regione = result[0]

        cursor.execute("""
            INSERT INTO clienti (
                nome,
                cognome,
                email,
                citta,
                id_regione
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id_cliente;
        """, (
            first_name,
            last_name,
            email,
            city,
            id_regione
        ))

        id_cliente = cursor.fetchone()[0]

        customer_ids[email] = id_cliente

    return customer_ids

# funzione per ristabilire la quantità disponibile sopra a una certa soglia
def replenish_inventory(cursor):

    # cerco le scorte insufficienti
    cursor.execute("""
        SELECT
            id_magazzino,
            id_prodotto,
            quantita,
            scorta_minima
        FROM inventario
        WHERE quantita < scorta_minima
        FOR UPDATE;
    """)

    products_to_replenish = cursor.fetchall()

    updated_rows = 0

    for item in products_to_replenish:
        id_magazzino = item[0]
        id_prodotto = item[1]
        quantita_attuale = item[2]
        scorta_minima = item[3]

        quantita_obiettivo = math.ceil(scorta_minima * 1.50)

        quantita_da_aggiungere = (
            quantita_obiettivo - quantita_attuale
        )

        # L'ultimo AND serve a verificare nuovamente che la quantità sia
        # ancora inferiore alla scorta minima prima di modificare la riga.
        cursor.execute("""
            UPDATE inventario
            SET quantita = quantita + %s
            WHERE id_magazzino = %s
              AND id_prodotto = %s
              AND quantita < scorta_minima;
        """, (
            quantita_da_aggiungere,
            id_magazzino,
            id_prodotto
        ))

        updated_rows += cursor.rowcount

    return updated_rows

# funzione che inserisce le vendite nel database
def insert_sale(cursor, sale):
    id_cliente = sale[0]
    id_prodotto = sale[1]
    data_vendita = sale[2]
    quantita = sale[3]
    prezzo_unitario = sale[4]

    # Cerca i magazzini con disponibilità sufficiente.
    # Le righe selezionate vengono bloccate nella transazione.
    cursor.execute("""
        SELECT id_magazzino, quantita
        FROM inventario
        WHERE id_prodotto = %s
          AND quantita >= %s
        ORDER BY quantita DESC, id_magazzino
        FOR UPDATE;
    """, (id_prodotto, quantita))

    warehouses = cursor.fetchall()

    # Nessun magazzino può soddisfare questa richiesta.
    if not warehouses:
        return False

    # Sceglie il magazzino con più scorte.
    id_magazzino = warehouses[0][0]

    # Registra la vendita.
    cursor.execute("""
        INSERT INTO vendite (
            id_cliente,
            id_prodotto,
            id_magazzino,
            data_vendita,
            quantita,
            prezzo_unitario
        )
        VALUES (%s, %s, %s, %s, %s, %s);
    """, (
        id_cliente,
        id_prodotto,
        id_magazzino,
        data_vendita,
        quantita,
        prezzo_unitario
    ))

    # Scala le scorte dall'inventario
    cursor.execute("""
        UPDATE inventario
        SET quantita = quantita - %s
        WHERE id_magazzino = %s
          AND id_prodotto = %s
          AND quantita >= %s;
    """, (
        quantita,
        id_magazzino,
        id_prodotto,
        quantita
    ))

    if cursor.rowcount != 1:
        raise RuntimeError(
            "Aggiornamento dell'inventario non riuscito."
        )

    # Controlla le scorte minime dopo la vendita.
    replenish_inventory(cursor)

    # ritorna true se è andata a buon fine la vendita
    return True

# funzione che inserisce nuovi clienti controllando l'email univoca
def insert_new_customers(cursor, customers):
    customer_ids = {}

    # Recupero tutte le email già presenti nel database.
    cursor.execute("""
        SELECT email
        FROM clienti;
    """)

    existing_emails = {
        row[0] for row in cursor.fetchall()
    }

    # Attraverso i nuovi clienti generati.
    for customer in customers:
        first_name = customer[0]
        last_name = customer[1]
        email = customer[2]
        city = customer[3]
        country_code = customer[4]
        region = customer[5]

        # Se l'email esiste già, cerco una variante disponibile.
        original_email = email
        email_name, domain = original_email.rsplit("@", 1)

        counter = 2

        while email in existing_emails:
            email = f"{email_name}.{counter}@{domain}"
            counter += 1

        # Cerco la regione nel database.
        cursor.execute("""
            SELECT r.id_regione
            FROM regioni AS r
            JOIN paesi AS p
                ON r.id_paese = p.id_paese
            WHERE p.codice_iso = %s
              AND r.nome_regione = %s;
        """, (country_code, region))

        result = cursor.fetchone()

        if result is None:
            raise ValueError(
                f"Regione non trovata: {region}, {country_code}"
            )

        id_regione = result[0]

        # Inserisco il nuovo cliente.
        cursor.execute("""
            INSERT INTO clienti (
                nome,
                cognome,
                email,
                citta,
                id_regione
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id_cliente;
        """, (
            first_name,
            last_name,
            email,
            city,
            id_regione
        ))

        id_cliente = cursor.fetchone()[0]

        # Aggiorno le strutture usate durante l'inserimento.
        customer_ids[email] = id_cliente
        existing_emails.add(email)

    return customer_ids

def insert_missing_geography(cursor, countries, regions):
    country_ids = {}
    region_ids = {}

    inserted_countries = 0
    inserted_regions = 0

    # 1. Recupero i Paesi già presenti nel database.
    cursor.execute("""
        SELECT id_paese, nome_paese, codice_iso
        FROM paesi;
    """)

    existing_countries = cursor.fetchall()

    countries_by_iso = {
        row[2]: (row[0], row[1])
        for row in existing_countries
    }

    countries_by_name = {
        row[1].casefold(): (row[0], row[2])
        for row in existing_countries
    }

    # 2. Inserisco soltanto i Paesi mancanti.
    for codice_iso, nome_paese in countries.items():

        if codice_iso in countries_by_iso:
            id_paese, nome_esistente = countries_by_iso[codice_iso]

            if nome_esistente.casefold() != nome_paese.casefold():
                raise ValueError(
                    f"Il codice {codice_iso} è associato a "
                    f"'{nome_esistente}', non a '{nome_paese}'."
                )

        else:
            nome_key = nome_paese.casefold()

            if nome_key in countries_by_name:
                raise ValueError(
                    f"Il Paese '{nome_paese}' esiste già "
                    "con un altro codice ISO."
                )

            cursor.execute("""
                INSERT INTO paesi (nome_paese, codice_iso)
                VALUES (%s, %s)
                RETURNING id_paese;
            """, (nome_paese, codice_iso))

            id_paese = cursor.fetchone()[0]
            inserted_countries += 1

            countries_by_iso[codice_iso] = (
                id_paese,
                nome_paese
            )

            countries_by_name[nome_key] = (
                id_paese,
                codice_iso
            )

        country_ids[codice_iso] = id_paese

    # 3. Recupero le regioni già presenti.
    cursor.execute("""
        SELECT id_regione, nome_regione, id_paese
        FROM regioni;
    """)

    existing_regions = cursor.fetchall()

    regions_by_country = {}

    for id_regione, nome_regione, id_paese in existing_regions:
        key = (id_paese, nome_regione.casefold())
        regions_by_country[key] = id_regione

    # 4. Inserisco soltanto le regioni mancanti.
    for codice_iso, region_names in regions.items():

        if codice_iso not in country_ids:
            raise ValueError(
                f"Paese non trovato per le regioni: {codice_iso}"
            )

        id_paese = country_ids[codice_iso]
        region_ids[codice_iso] = {}

        for nome_regione in region_names:
            key = (id_paese, nome_regione.casefold())

            if key in regions_by_country:
                id_regione = regions_by_country[key]

            else:
                cursor.execute("""
                    INSERT INTO regioni (
                        nome_regione,
                        id_paese
                    )
                    VALUES (%s, %s)
                    RETURNING id_regione;
                """, (nome_regione, id_paese))

                id_regione = cursor.fetchone()[0]
                inserted_regions += 1

                regions_by_country[key] = id_regione

            region_ids[codice_iso][nome_regione] = id_regione

    return {
        "country_ids": country_ids,
        "region_ids": region_ids,
        "inserted_countries": inserted_countries,
        "inserted_regions": inserted_regions
    }

# funzione che restituisce gli id dei clienti
def get_customers(cursor):
    cursor.execute("""
        SELECT id_cliente
        FROM clienti
        ORDER BY id_cliente;
    """)

    return cursor.fetchall()

# funzione che restituisce id magazzino e prodotto, quantità e prezzo
def get_inventory(cursor):
    cursor.execute("""
        SELECT
            i.id_magazzino,
            i.id_prodotto,
            i.quantita,
            p.prezzo
        FROM inventario AS i
        JOIN prodotti AS p
            ON p.id_prodotto = i.id_prodotto
        WHERE i.quantita > 0
        ORDER BY i.id_magazzino, i.id_prodotto;
    """)

    return cursor.fetchall()

# funzione che recupera id, nome e prezzo del prodotto
def get_products(cursor):
    cursor.execute("""
        SELECT id_prodotto, nome_prodotto, prezzo
        FROM prodotti
        ORDER BY nome_prodotto;
    """)

    return cursor.fetchall()