def create_map_iso():
    mappa = {}    # creo un dizionario vuoto

    country_path = "../data/countryInfo.txt"

    with open(country_path, "r", encoding="utf-8") as file:
        for row in file:
            if not row.startswith("#"):
                field = row.strip().split("\t")

                codice_iso_2 = field[0]
                codice_iso_3 = field[1]

                mappa[codice_iso_2] = codice_iso_3
                # mappa[codice_iso_2] è la chiave
                # codice_iso_3 è il valore
                # così ho costruito la mappa/dizionario chiave-valore
    return mappa
# Esempio di risultato:
# {
#     "IT": "ITA",
#     "FR": "FRA",
#     "DE": "DEU",
#     ...
# }

def read_country():
    paesi = {}

    country_path = "../data/countryInfo.txt"

    with open(country_path, "r", encoding="utf-8") as file:
        for row in file:
            if not row.startswith("#"):
                field = row.strip().split("\t")

                codice_iso_3 = field[1]
                nome_paese = field[4]

                paesi[codice_iso_3] = nome_paese

    return paesi
# Esempio di risultato:
# {
#     "ITA": "Italy",
#     "FRA": "France",
#     "DEU": "Germany",
#     ...
# }

def read_region(iso_map, chosen_country):
    regions = {}

    region_path = "../data/admin1CodesASCII.txt"

    with open(region_path, "r", encoding="utf-8") as file:
        for row in file:
            field = row.strip().split("\t")

            amm_code = field[0]
            region_name = field[1]

            codice_iso_2 = amm_code.split(".")[0]
            codice_iso_3 = iso_map[codice_iso_2]

            if codice_iso_3 in chosen_country:
                if codice_iso_3 not in regions:
                    regions[codice_iso_3] = []

                regions[codice_iso_3].append(region_name)

    return regions
# Esempio di risultato:
# {
#     "ITA": [
#         "Abruzzo",
#         "Basilicata",
#         "Calabria",
#         ...
#     ],
#     "FRA": [
#         "Auvergne-Rhone-Alpes",
#         "Bourgogne-Franche-Comte",
#         ...
#     ],
#     ...
# }