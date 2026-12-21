from datetime import date
import random
from database_operations import insert_customers, insert_new_customers, get_customers, get_products, get_inventory, insert_sale
from data_generation import generate_sale, generate_sale_price, generate_new_customers

# funzione che seleziona id, nome e codice del paese
def select_country(cursor):
    cursor.execute("""
        SELECT id_paese, nome_paese, codice_iso
        FROM paesi
        ORDER BY nome_paese;
    """)

    countries = cursor.fetchall()

    if not countries:
        raise ValueError("Nessun Paese presente nel database.")

    print("\nSeleziona il Paese:\n")

    for index, country in enumerate(countries, start=1):
        print(f"{index}. {country[1]}")

    while True:
        scelta = input("\nInserisci il numero del Paese: ").strip()

        try:
            indice = int(scelta)

            if 1 <= indice <= len(countries):
                id_paese, nome_paese, codice_iso = countries[indice - 1]
                return id_paese, nome_paese, codice_iso

            print("Numero fuori dall'elenco. Riprova.")

        except ValueError:
            print("Inserisci un numero valido.")

def select_region(cursor, id_paese):
    cursor.execute("""
        SELECT id_regione, nome_regione
        FROM regioni
        WHERE id_paese = %s
        ORDER BY nome_regione;
    """, (id_paese,))

    regioni = cursor.fetchall()

    if not regioni:
        raise ValueError("Nessuna regione trovata per questo Paese.")

    print("\n--- SELEZIONA LA REGIONE ---")

    for numero, regione in enumerate(regioni, start=1):
        print(f"{numero}. {regione[1]}")

    while True:
        scelta = input("\nNumero della regione: ").strip()

        try:
            indice = int(scelta)

            if 1 <= indice <= len(regioni):
                return regioni[indice - 1]

            print("Numero fuori dall'elenco.")

        except ValueError:
            print("Inserisci un numero valido.")


# funzione che inserisce un cliente in modo manuale
def insert_new_customer(connection, cursor):
    try:
        nome = input("Nome: ").strip()
        cognome = input("Cognome: ").strip()
        email = input("Email: ").strip()

        # 1. Selezione del Paese
        id_paese, nome_paese, codice_paese = select_country(cursor)
        print(f"Paese selezionato: {nome_paese}")

        # 2. Selezione della regione
        id_regione, regione = select_region(cursor, id_paese)
        print(f"Regione selezionata: {regione}")

        # 3. Inserimento della città
        citta = input("Città: ").strip()

        if not all([nome, cognome, email, citta]):
            raise ValueError("Tutti i campi sono obbligatori.")

        # Inserimento tramite la funzione già esistente
        customer_ids = insert_customers(
            cursor,
            [(nome, cognome, email, citta, codice_paese, regione)]
        )

        connection.commit()

        id_cliente = customer_ids[email]

        print("\nCliente inserito correttamente.")
        print(f"ID cliente: {id_cliente}")
        print(f"Paese: {nome_paese}")
        print(f"Regione: {regione}")
        print(f"Città: {citta}")

    except Exception as errore:
        connection.rollback()
        print("Impossibile inserire il cliente:", errore)

# funzione che simula una vendita
def simulate_sale(connection, cursor):
    try:
        # 1. Recupero i clienti e l'inventario dal database.
        customers = get_customers(cursor)
        inventory = get_inventory(cursor)

        # 2. Genero una vendita con la data odierna.
        rng = random.Random()
        data_oggi = date.today()

        sale = generate_sale(
            customers,
            inventory,
            rng,
            sale_date=data_oggi
        )

        # 3. Provo a registrare la vendita.
        result = insert_sale(cursor, sale)

        if result:
            connection.commit()

            id_cliente, id_prodotto, data_vendita, quantita, prezzo = sale

            print("\nVendita registrata correttamente!")
            print(f"ID cliente: {id_cliente}")
            print(f"ID prodotto: {id_prodotto}")
            print(f"Data vendita: {data_vendita}")
            print(f"Quantità: {quantita}")
            print(f"Prezzo unitario: {prezzo}")

        else:
            connection.rollback()
            print(
                "\nVendita non registrata: "
                "nessun magazzino dispone di scorte sufficienti."
            )

    except Exception as errore:
        connection.rollback()
        print("Errore durante la simulazione:", errore)

# funzione che inserisce una vendita specifica
def insert_specific_sale(connection, cursor):
    try:
        # 1. Recupero i clienti disponibili.
        customers = get_customers(cursor)

        if not customers:
            raise ValueError("Nessun cliente presente nel database.")

        print("\n--- SELEZIONA IL CLIENTE ---")

        for numero, customer in enumerate(customers, start=1):
            print(f"{numero}. ID cliente: {customer[0]}")

        while True:
            scelta = input("Numero del cliente: ").strip()

            try:
                indice = int(scelta)

                if 1 <= indice <= len(customers):
                    id_cliente = customers[indice - 1][0]
                    break

                print("Numero fuori dall'elenco.")

            except ValueError:
                print("Inserisci un numero valido.")

        # 2. Recupero i prodotti disponibili.
        products = get_products(cursor)

        if not products:
            raise ValueError("Nessun prodotto presente nel database.")

        print("\n--- SELEZIONA IL PRODOTTO ---")

        for numero, product in enumerate(products, start=1):
            id_prodotto, nome_prodotto, prezzo_listino = product

            print(
                f"{numero}. {nome_prodotto} "
                f"- Prezzo di listino: {prezzo_listino} €"
            )

        while True:
            scelta = input("Numero del prodotto: ").strip()

            try:
                indice = int(scelta)

                if 1 <= indice <= len(products):
                    id_prodotto, nome_prodotto, prezzo_listino = (
                        products[indice - 1]
                    )
                    break

                print("Numero fuori dall'elenco.")

            except ValueError:
                print("Inserisci un numero valido.")

        # 3. Richiedo la quantità.
        while True:
            scelta = input("Quantità da vendere: ").strip()

            try:
                quantita = int(scelta)

                if quantita > 0:
                    break

                print("La quantità deve essere maggiore di zero.")

            except ValueError:
                print("Inserisci una quantità intera valida.")

        # 4. Imposto la data odierna.
        data_vendita = date.today()

        # 5. Calcolo automaticamente il prezzo unitario.
        rng = random.Random()

        prezzo_unitario, sconto = generate_sale_price(
            prezzo_listino,
            data_vendita,
            rng
        )

        # 6. Preparo la vendita nel formato richiesto.
        sale = (
            id_cliente,
            id_prodotto,
            data_vendita,
            quantita,
            prezzo_unitario
        )

        # 7. Registro la vendita e aggiorno l'inventario.
        result = insert_sale(cursor, sale)

        if result:
            connection.commit()

            print("\nVendita registrata correttamente!")
            print(f"ID cliente: {id_cliente}")
            print(f"Prodotto: {nome_prodotto}")
            print(f"Data vendita: {data_vendita}")
            print(f"Quantità: {quantita}")
            print(f"Prezzo di listino: {prezzo_listino} €")
            print(f"Prezzo di vendita unitario: {prezzo_unitario} €")
            print(
                f"Totale vendita: "
                f"{prezzo_unitario * quantita} €"
            )

        else:
            connection.rollback()
            print(
                "\nVendita non registrata: "
                "nessun magazzino dispone di scorte sufficienti."
            )

    except Exception as errore:
        connection.rollback()
        print("Errore durante la registrazione:", errore)

# funzione che simula nuovi clienti e nuove vendite
def simulate_customers_and_sales(connection, cursor):
    try:
        # 1. Chiedo quanti nuovi clienti generare.
        while True:
            scelta = input(
                "\nQuanti nuovi clienti vuoi generare (0-50)? "
            ).strip()

            try:
                numero_clienti = int(scelta)

                if 0 <= numero_clienti <= 50:
                    break

                print("Inserisci un numero compreso tra 0 e 50.")

            except ValueError:
                print("Inserisci un numero intero valido.")

        # 2. Genero e inserisco i nuovi clienti.
        customers_to_insert = generate_new_customers(numero_clienti)

        insert_new_customers(cursor, customers_to_insert)

        # Prima transazione: confermo i clienti.
        connection.commit()

        print(
            f"\nInseriti correttamente "
            f"{numero_clienti} nuovi clienti."
        )

    except Exception as errore:
        connection.rollback()
        print("Errore durante l'inserimento dei clienti:", errore)
        return

    # La transazione dei clienti è conclusa.
    # Eventuali errori successivi non annulleranno questi inserimenti.

    try:
        # 3. Chiedo quante vendite simulare.
        while True:
            scelta = input(
                "\nQuante vendite vuoi simulare (0-50)? "
            ).strip()

            try:
                numero_vendite = int(scelta)

                if 0 <= numero_vendite <= 50:
                    break

                print("Inserisci un numero compreso tra 0 e 50.")

            except ValueError:
                print("Inserisci un numero intero valido.")

        # 4. Recupero i dati aggiornati dal database.
        customers = get_customers(cursor)
        inventory = get_inventory(cursor)

        if not customers:
            raise ValueError("Nessun cliente disponibile.")

        if not inventory:
            raise ValueError("Nessun prodotto disponibile nell'inventario.")

        # 5. Preparo la simulazione.
        rng = random.Random()
        data_oggi = date.today()

        vendite_riuscite = 0
        vendite_non_riuscite = 0

        # 6. Genero e registro le vendite.
        for numero in range(1, numero_vendite + 1):

            sale = generate_sale(
                customers,
                inventory,
                rng,
                sale_date=data_oggi
            )

            result = insert_sale(cursor, sale)

            if result:
                vendite_riuscite += 1
                print(
                    f"Vendita {numero}/{numero_vendite}: "
                    "registrata."
                )
            else:
                vendite_non_riuscite += 1
                print(
                    f"Vendita {numero}/{numero_vendite}: "
                    "non registrata per scorte insufficienti."
                )

            # Aggiorno l'inventario dopo ogni tentativo di vendita.
            inventory = get_inventory(cursor)

            print("Inventario aggiornato dopo la vendita.")

        # Seconda transizione: Confermo tutte le vendite riuscite.
        connection.commit()

        print("\n--- RIEPILOGO SIMULAZIONE ---")
        print(f"Nuovi clienti inseriti: {numero_clienti}")
        print(f"Vendite richieste: {numero_vendite}")
        print(f"Vendite registrate: {vendite_riuscite}")
        print(f"Vendite non registrate: {vendite_non_riuscite}")

    except Exception as errore:
        connection.rollback()
        print("Errore durante la simulazione delle vendite:", errore)
        print(
            "I nuovi clienti già confermati rimangono nel database."
        )