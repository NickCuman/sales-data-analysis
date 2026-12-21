import os

# Importa il driver che permette a Python di collegarsi a PostgreSQL.
import psycopg

# Importa la funzione che carica le variabili dal file .env.
from dotenv import load_dotenv

# Legge il file .env e rende disponibili le variabili definite al suo interno.
load_dotenv()


def get_connection():
    # Elenco dei parametri necessari per stabilire la connessione.
    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    # Individua le variabili mancanti oppure valorizzate con una stringa vuota.
    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    # Se manca almeno un parametro, interrompe l'esecuzione
    # e comunica quali variabili devono essere configurate.
    if missing_variables:
        raise ValueError(
            "Parametri di connessione mancanti nel file .env: "
            + ", ".join(missing_variables)
        )

    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection




