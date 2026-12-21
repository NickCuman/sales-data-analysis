import random

from database_connection import get_connection
from data_generation import generate_sale
from database_operations import insert_sale


NUMBER_OF_SALES = 10000
MAX_REPLACEMENTS_PER_SALE = 10000

connection = None
cursor = None

try:
    connection = get_connection()
    cursor = connection.cursor()

    rng = random.Random(2026)

    # Impedisce esecuzioni simultanee dello stesso caricamento.
    cursor.execute("""
            SELECT pg_advisory_xact_lock(2026, 10000);
        """)

    # Verifica che il caricamento non sia già stato effettuato.
    cursor.execute("""
            SELECT EXISTS (
                SELECT 1
                FROM vendite
            );
        """)

    vendite_esistenti = cursor.fetchone()[0]

    if vendite_esistenti:
        raise RuntimeError(
            "CARICAMENTO BLOCCATO: "
            "la tabella vendite contiene già dei dati. "
            "Il caricamento iniziale può essere eseguito "
            "soltanto una volta."
        )

    # Verifica che i dati necessari siano disponibili.
    cursor.execute("""
            SELECT
                EXISTS (SELECT 1 FROM clienti),
                EXISTS (SELECT 1 FROM prodotti),
                EXISTS (
                    SELECT 1
                    FROM inventario
                    WHERE quantita > 0
                );
        """)

    clienti_presenti, prodotti_presenti, inventario_disponibile = (
        cursor.fetchone()
    )

    if not clienti_presenti:
        raise RuntimeError("Nessun cliente disponibile.")

    if not prodotti_presenti:
        raise RuntimeError("Nessun prodotto disponibile.")

    if not inventario_disponibile:
        raise RuntimeError("Nessuna disponibilità di inventario.")

    # Recupera i clienti.
    cursor.execute("""
        SELECT id_cliente
        FROM clienti
        ORDER BY id_cliente;
    """)

    # customers è una lista di tuple
    customers = cursor.fetchall()

    # Recupera inventario e prezzi.
    cursor.execute("""
        SELECT
            i.id_magazzino,
            i.id_prodotto,
            i.quantita,
            p.prezzo
        FROM inventario AS i
        JOIN prodotti AS p
            ON i.id_prodotto = p.id_prodotto
        ORDER BY i.id_prodotto, i.id_magazzino;
    """)

    # recupero l'inventario
    inventory = cursor.fetchall()


    # in python una lista vuota è considerato falso
    if not customers:
        raise ValueError("Nessun cliente disponibile.")

    if not inventory:
        raise ValueError("Inventario vuoto.")

    # Genera tutte le vendite candidate.
    sales = [
        generate_sale(customers, inventory, rng)
        for _ in range(NUMBER_OF_SALES)
    ]

    # prima le genero e poi le ordino così posso inserirle in ordine cronologico
    # Ordina dalla data più vecchia alla più recente.
    sales.sort(key=lambda sale: sale[2])

    inserted_sales = 0
    replacement_attempts = 0

    # Registra una vendita alla volta.
    for sale in sales:

        current_sale = sale
        replacements_for_sale = 0

        while True:

            success = insert_sale(cursor, current_sale)

            if success:
                inserted_sales += 1
                break

            # La vendita non è soddisfacibile:
            # genera una nuova richiesta con la stessa data.
            replacements_for_sale += 1
            replacement_attempts += 1

            if replacements_for_sale > MAX_REPLACEMENTS_PER_SALE:
                raise RuntimeError(
                    "Impossibile soddisfare una vendita "
                    f"datata {sale[2]}. "
                    "Verificare le scorte disponibili."
                )

            # se non è possibile inserire una vendite ne genero una nuova con
            # la stessa data
            current_sale = generate_sale(
                customers,
                inventory,
                rng,
                sale_date=sale[2]
            )

        # monitoro lo stato di avanzamento del caricamento vendite
        if inserted_sales % 100 == 0:
            print(
                f"Vendite registrate: "
                f"{inserted_sales}/{NUMBER_OF_SALES}"
            )

    # Conferma vendite, aggiornamenti e rifornimenti.
    connection.commit()

    print("Caricamento completato.")
    print(f"Vendite inserite: {inserted_sales}")
    print(f"Tentativi di sostituzione: {replacement_attempts}")

except Exception as errore:
    if connection is not None:
        connection.rollback()

    print("Errore durante il caricamento:", errore)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()

    print("Connessione chiusa.")