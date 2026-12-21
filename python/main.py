# simula le vendite e aggiorna l'inventario, senza reinserire Paesi, regioni, prodotti,
# magazzini o clienti.

from database_connection import get_connection
from main_functions import insert_new_customer, simulate_sale, insert_specific_sale, simulate_customers_and_sales



def mostra_menu():
    print("\n========== SALES PROJECT ==========")
    print("1. Inserire un nuovo cliente")
    print("2. Registrare una vendita specifica")
    print("3. Simulare una vendita per un cliente esistente")
    print("4. Simulare nuovi clienti e nuove vendite")
    print("0. Uscire dal programma")
    print("===================================")


def main():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        print("Connessione riuscita!")

        cursor = connection.cursor()
        print("Database pronto per le simulazioni.")

        while True:
            mostra_menu()
            scelta = input("Seleziona un'opzione: ").strip()

            if scelta == "0":
                print("Uscita dal programma.")
                break

            elif scelta == "1":
                print("INSERISCI I DATI PERSONALI")
                insert_new_customer(connection, cursor)

            elif scelta == "2":
                print("\n--- REGISTRAZIONE VENDITA ---")
                insert_specific_sale(connection, cursor)

            elif scelta == "3":
                simulate_sale(connection, cursor)

            elif scelta == "4":
                simulate_customers_and_sales(connection, cursor)

            else:
                print("Scelta non valida. Inserisci un numero da 0 a 4.")

    except Exception as errore:
        if connection is not None:
            connection.rollback()

        print("Errore:", errore)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

        print("Connessione chiusa!")


if __name__ == "__main__":
    main()

# main() contiene il programma operativo.
# get_connection() apre la connessione a PostgreSQL.
# cursor permetterà di eseguire le query SQL necessarie alle simulazioni.
# rollback() annulla eventuali modifiche non confermate in caso di errore.
# finally chiude le risorse anche quando si verifica un problema.
# if __name__ == "__main__": esegue main() quando avvii direttamente questo file.

