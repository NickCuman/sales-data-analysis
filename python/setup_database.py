# file che serve per caricare i dati in modo definitivo

from database_connection import get_connection
from read_geonames import create_map_iso, read_region, read_country
from database_operations import insert_countries, insert_missing_geography, insert_regions, insert_customers, insert_products, insert_inventory, insert_magazzini
from data_generation import generate_products, generate_customers, generate_magazzini, generate_inventory, generate_warehouse_assortment

# paesi caricati all'inizio
chosen_country = {
    "ITA",
    "FRA",
    "DEU",
    "ESP",
    "PRT",
    "NLD",
    "BEL",
    "GBR",
    "USA",
    "CAN",
    "CHN",
    "JPN"
}

countries = read_country()
iso_map = create_map_iso()
regions = read_region(
    iso_map,
    chosen_country
)

connection = get_connection()
print("Connessione Riuscita!")
cursor = connection.cursor()

try:

    # ==================================================
    # CONTROLLO DI SICUREZZA
    # Il database deve essere completamente vuoto.
    # ==================================================

    cursor.execute("""
        SELECT
            EXISTS (SELECT 1 FROM paesi)
            OR EXISTS (SELECT 1 FROM regioni)
            OR EXISTS (SELECT 1 FROM clienti)
            OR EXISTS (SELECT 1 FROM prodotti)
            OR EXISTS (SELECT 1 FROM magazzini)
            OR EXISTS (SELECT 1 FROM vendite)
            OR EXISTS (SELECT 1 FROM inventario);
    """)

    database_popolato = cursor.fetchone()[0]

    if database_popolato:
        raise RuntimeError(
            "Inizializzazione bloccata: "
            "il database contiene già dei dati. "
            "Nessuna modifica è stata effettuata."
        )

    print("Controllo superato: database vuoto.")


    # Inserisco i 12 Paesi iniziali.
    country_ids = insert_countries(
        cursor,
        chosen_country,
        countries
    )

    # Inserisco le regioni dei 12 Paesi.
    regions_ids = insert_regions(
        cursor,
        regions,
        country_ids
    )

    # Carico tutti i Paesi e le regioni mancanti.
    all_countries = read_country()
    all_regions = read_region(
        iso_map,
        set(all_countries.keys())
    )

    geography_result = insert_missing_geography(
        cursor,
        all_countries,
        all_regions
    )

    print(
        "Nuovi Paesi:",
        geography_result["inserted_countries"]
    )
    print(
        "Nuove regioni:",
        geography_result["inserted_regions"]
    )

    products = generate_products()      #genero i prodotti

    product_ids = insert_products(
        cursor,
        products
    )

    magazzini = generate_magazzini()

    magazzini_ids = insert_magazzini(
        cursor,
        magazzini
    )

    assortment = generate_warehouse_assortment(
        products,
        magazzini
    )

    inventory = generate_inventory(assortment)

    insert_inventory(
        cursor,
        inventory,
        magazzini_ids,
        product_ids
    )

    clienti = generate_customers()

    clienti_ids = insert_customers(cursor, clienti)

    connection.commit()
    print("Paesi, regioni e prodotti inseriti correttamente.")
    print(f"Prodotti generati: {len(products)}")
    print(f"Prodotti inseriti: {len(product_ids)}")
    print(f"Magazzini generati: {len(magazzini)}")
    print(f"Magazzini inseriti: {len(magazzini_ids)}")
    print(f"Assortment generati: {len(assortment)}")
    print(f"Assortment inseriti: {len(inventory)}")
    print(f"Clienti generati: {len(clienti)}")
    print(f"Clienti inseriti: {len(clienti_ids)}")

except Exception as errore:
    connection.rollback()
    print("Errore:", errore)

finally:        # clausola che esegue sia se tutto va bene sia se si verifica un errore.
    cursor.close()
    connection.close()
    print("Connessione Chiusa!")