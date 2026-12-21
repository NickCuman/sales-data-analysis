import random
import hashlib
import calendar
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

SALES_START_DATE = date(2023, 1, 1)
SALES_END_DATE = date(2026, 10, 15)

products_catalog = {
    "Laptop": {
        "category": "Elettronica",
        "brands": {
            "Lenovo": {
                '12"': (1000, 1300),
                '15"': (1300, 1600)
            },
            "HP": {
                '10"': (900, 1200),
                '14"': (1200, 1500)
            },
            "Dell": {
                '13"': (1100, 1400),
                '15"': (1400, 1800)
            },
            "Apple": {
                '13"': (1400, 1700),
                '14"': (1600, 2000)
            }
        }
    },

    "Smartphone": {
        "category": "Elettronica",
        "brands": {
            "Samsung": {
                "Galaxy S24": (700, 900),
                "Galaxy A55": (400, 550)
            },
            "Apple": {
                "iPhone 17": (900, 1100),
                "iPhone 17 Pro": (1200, 1300),
                "iPhone 18": (1100, 1300),
                "iPhone 18 Pro": (1500, 1800)
            },
            "Google": {
                "Pixel 8": (500, 700),
                "Pixel 9": (600, 800)
            }
        }
    },

    "Tablet": {
        "category": "Elettronica",
        "brands": {
            "Apple": {
                "iPad Air": (500, 750),
                "iPad Pro": (900, 1200)
            },
            "Samsung": {
                "Galaxy Tab S9": (600, 850),
                "Galaxy Tab S10": (800, 1100)
            },
            "Lenovo": {
                "Tab M10": (200, 350),
                "Tab P12": (350, 550)
            }
        }
    },

    "Tastiera": {
        "category": "Accessori",
        "brands": {
            "Logitech": {
                "K380": (30, 60),
                "MX Keys": (80, 130)
            },
            "Microsoft": {
                "Designer": (50, 90),
                "Ergonomic": (70, 120)
            },
            "Razer": {
                "BlackWidow": (100, 160),
                "Huntsman": (120, 200)
            }
        }
    },

    "Mouse": {
        "category": "Accessori",
        "brands": {
            "Logitech": {
                "MX Master 3S": (80, 120),
                "M185": (15, 30)
            },
            "Microsoft": {
                "Bluetooth Mouse": (20, 40),
                "Modern Mobile": (30, 50)
            },
            "Razer": {
                "DeathAdder": (40, 70),
                "Basilisk": (60, 100)
            }
        }
    },

    "Stampante": {
        "category": "Accessori",
        "brands": {
            "HP": {
                "DeskJet": (70, 130),
                "LaserJet": (150, 300)
            },
            "Canon": {
                "PIXMA": (80, 150),
                "MAXIFY": (150, 300)
            },
            "Epson": {
                "EcoTank": (180, 350),
                "WorkForce": (120, 250)
            }
        }
    },

    "Scarpe da running": {
        "category": "Abbigliamento",
        "brands": {
            "Nike": {
                "Air": (70, 120),
                "Pegasus": (100, 160)
            },
            "Adidas": {
                "Ultraboost": (120, 180),
                "Supernova": (80, 130)
            },
            "Asics": {
                "Gel-Kayano": (120, 180),
                "Gel-Nimbus": (110, 170)
            }
        }
    },

    "Maglietta": {
        "category": "Abbigliamento",
        "brands": {
            "Nike": {
                "Basic": (30, 50),
                "Sport": (40, 70)
            },
            "Adidas": {
                "Classic": (30, 50),
                "Performance": (40, 70)
            },
            "Puma": {
                "Essential": (30, 50),
                "Active": (40, 65)
            }
        }
    },

    "Jeans": {
        "category": "Abbigliamento",
        "brands": {
            "Levi's": {
                "501": (70, 120),
                "511": (70, 120)
            },
            "Diesel": {
                "D-Strukt": (100, 170),
                "B-Five": (90, 160)
            },
            "Lee": {
                "Regular": (50, 90),
                "Slim": (60, 100)
            }
        }
    },

    "Felpa": {
        "category": "Abbigliamento",
        "brands": {
            "Nike": {
                "Windrunner": (80, 130),
                "Tech": (100, 160)
            },
            "Adidas": {
                "Essentials": (60, 100),
                "Terrex": (80, 130)
            },
            "The North Face": {
                "Horizon": (90, 140),
                "Resolve": (100, 160)
            }
        }
    },

    "Macchina da caffe": {
        "category": "Casa",
        "brands": {
            "DeLonghi": {
                "Magnifica": (300, 550),
                "HotPoint": (150, 300)
            },
            "Philips": {
                "Series 2200": (250, 400),
                "Series 3200": (350, 550)
            },
            "Nespresso": {
                "Vertuo": (120, 250),
                "Essenza": (80, 180)
            }
        }
    },

    "Lampada da scrivania": {
        "category": "Casa",
        "brands": {
            "Philips": {
                "LED": (20, 40),
                "Hue": (40, 70)
            },
            "IKEA": {
                "Forsa": (20, 35),
                "Ranarp": (25, 45)
            },
            "Xiaomi": {
                "Mi LED": (25, 45),
                "Desk Lamp 2": (30, 55)
            }
        }
    },

    "Aspirapolvere": {
        "category": "Casa",
        "brands": {
            "Dyson": {
                "V8": (250, 400),
                "V12": (450, 600)
            },
            "Philips": {
                "PowerPro": (200, 350),
                "SpeedPro": (250, 400)
            },
            "Bosch": {
                "Serie 4": (200, 300),
                "Serie 6": (300, 450)
            }
        }
    }
}

def generate_products():
    products = []

    for product_type, product_info in products_catalog.items():

        category = product_info["category"]

        for brand, models in product_info["brands"].items():

            for model, price_range in models.items():

                min_price, max_price = price_range

                product_name = f"{product_type} {brand} {model}"

                seed = int(
                    hashlib.sha256(product_name.encode()).hexdigest(),
                    16
                )

                generator = random.Random(seed)

                price = round(
                    generator.uniform(min_price, max_price),
                    2
                )

                unit_cost = generate_product_cost(
                    product_name,
                    price
                )

                product = (
                    product_name,
                    category,
                    price,
                    unit_cost
                )

                products.append(product)

    return products

#products = generate_products()
#for product in products:
#    print(product)
#print("Numero prodotti:", len(products))

warehouses_catalog = [
    ("MAG-ITA-01", "Milano", "ITA", "Lombardy"),
    ("MAG-ITA-02", "Roma", "ITA", "Lazio"),
    ("MAG-ITA-03", "Bologna", "ITA", "Emilia-Romagna"),

    ("MAG-FRA-01", "Paris", "FRA", "Île-de-France"),
    ("MAG-FRA-02", "Lyon", "FRA", "Auvergne-Rhône-Alpes"),

    ("MAG-DEU-01", "Berlin", "DEU", "State of Berlin"),
    ("MAG-DEU-02", "Munich", "DEU", "Bavaria"),
    ("MAG-DEU-03", "Hamburg", "DEU", "Hamburg"),

    ("MAG-ESP-01", "Madrid", "ESP", "Madrid"),
    ("MAG-ESP-02", "Barcelona", "ESP", "Catalonia"),

    ("MAG-PRT-01", "Lisbon", "PRT", "Lisbon"),
    ("MAG-PRT-02", "Porto", "PRT", "Porto"),

    ("MAG-NLD-01", "Amsterdam", "NLD", "North Holland"),
    ("MAG-NLD-02", "Rotterdam", "NLD", "South Holland"),
    ("MAG-NLD-03", "Eindhoven", "NLD", "North Brabant"),

    ("MAG-BEL-01", "Brussels", "BEL", "Brussels Capital"),
    ("MAG-BEL-02", "Antwerp", "BEL", "Flanders"),

    ("MAG-GBR-01", "London", "GBR", "England"),
    ("MAG-GBR-02", "Manchester", "GBR", "England"),
    ("MAG-GBR-03", "Glasgow", "GBR", "Scotland"),

    ("MAG-USA-01", "New York", "USA", "New York"),
    ("MAG-USA-02", "Los Angeles", "USA", "California"),
    ("MAG-USA-03", "Chicago", "USA", "Illinois"),

    ("MAG-CAN-01", "Toronto", "CAN", "Ontario"),
    ("MAG-CAN-02", "Vancouver", "CAN", "British Columbia"),

    ("MAG-CHN-01", "Shanghai", "CHN", "Shanghai"),
    ("MAG-CHN-02", "Beijing", "CHN", "Beijing"),
    ("MAG-CHN-03", "Guangzhou", "CHN", "Guangdong"),

    ("MAG-JPN-01", "Tokyo", "JPN", "Tokyo"),
    ("MAG-JPN-02", "Osaka", "JPN", "Osaka"),
]

def generate_magazzini():
    magazzini = []
    for nome_magazzino, citta, codice_paese, nome_regione in warehouses_catalog:
        magazzino = (
            nome_magazzino,
            citta,
            codice_paese,
            nome_regione
        )

        magazzini.append(magazzino)

    return magazzini

# funzione che crea l'assortimento nei magazzini: decide quali prodotti assegnare a
# ogni magazzino.
# ogni magazzino deve almeno un prodotto di ciascuna categoria
def generate_warehouse_assortment(products, warehouses):
    assortment = {}

    categories = {}

    for product in products:
        product_name = product[0]
        category = product[1]

        if category not in categories:
            categories[category] = []

        categories[category].append(product)

    for warehouse in warehouses:
        warehouse_name = warehouse[0]

        seed = int(
            hashlib.sha256(
                warehouse_name.encode()
            ).hexdigest(),
            16
        )

        generator = random.Random(seed)

        selected_products = []

        for category_products in categories.values():
            selected_product = generator.choice(
                category_products
            )

            selected_products.append(selected_product)
        # se ci fermassimo qua avremo solo 4 prodotti dentro al magazzino (uno per ogni categoria)

        # questi sono i prodotti non selezionati prima
        remaining_products = [
            product
            for product in products
            if product not in selected_products
        ]

        total_products = len(products)

        min_products = int(total_products * 0.50)
        max_products = int(total_products * 0.75)

        number_of_products = generator.randint(
            min_products,
            max_products
        )

        # sample(lista, n): Seleziona n elementi senza ripetizioni
        additional_products = generator.sample(
            remaining_products,
            number_of_products - len(selected_products)
        )

        # uso extend per aggiungere i prodotti di una lista
        # all'interno di un'altra lista
        selected_products.extend(additional_products)

        assortment[warehouse_name] = selected_products

    return assortment

#generate_inventory() aggiungerà quantità e scorta minima.
def generate_inventory(assortment):
    inventory = []

    stock_ranges = {
        "Elettronica": {
            "quantita": (5, 40),
            "scorta_minima": (3, 8)
        },
        "Accessori": {
            "quantita": (30, 200),
            "scorta_minima": (10, 30)
        },
        "Abbigliamento": {
            "quantita": (20, 150),
            "scorta_minima": (10, 25)
        },
        "Casa": {
            "quantita": (10, 80),
            "scorta_minima": (5, 15)
        }
    }

    for warehouse_name, products in assortment.items():

        for product in products:
            product_name = product[0]
            category = product[1]

            min_quantity, max_quantity = (
                stock_ranges[category]["quantita"]
            )

            min_stock, max_stock = (
                stock_ranges[category]["scorta_minima"]
            )

            quantity_seed = int(
                hashlib.sha256(
                    f"{warehouse_name}|{product_name}|quantity".encode()
                ).hexdigest(),
                16
            )

            quantity_generator = random.Random(quantity_seed)

            quantity = quantity_generator.randint(
                min_quantity,
                max_quantity
            )

            minimum_seed = int(
                hashlib.sha256(
                    f"{warehouse_name}|{product_name}|minimum".encode()
                ).hexdigest(),
                16
            )

            minimum_generator = random.Random(minimum_seed)

            scorta_minima = minimum_generator.randint(
                min_stock,
                max_stock
            )

            inventory.append((
                warehouse_name,
                product_name,
                scorta_minima,
                quantity
            ))

    return inventory

#insert_inventory() si occuperà delle righe SQL.


cities_catalog = {
    "USA": [
        ("New York", "New York"),
        ("Los Angeles", "California"),
        ("Chicago", "Illinois"),
        ("Houston", "Texas"),
        ("Seattle", "Washington"),
        ("Miami", "Florida"),
        ("Boston", "Massachusetts"),
        ("Dallas", "Texas"),
        ("San Francisco", "California"),
        ("Denver", "Colorado"),
        ("Atlanta", "Georgia"),
        ("Phoenix", "Arizona"),
    ],

    "ITA": [
        ("Milano", "Lombardy"),
        ("Roma", "Lazio"),
        ("Bologna", "Emilia-Romagna"),
        ("Torino", "Piedmont"),
        ("Venezia", "Veneto"),
        ("Firenze", "Tuscany"),
        ("Napoli", "Campania"),
        ("Palermo", "Sicily"),
        ("Genova", "Liguria"),
    ],

    "DEU": [
        ("Berlin", "State of Berlin"),
        ("Munich", "Bavaria"),
        ("Hamburg", "Hamburg"),
        ("Frankfurt", "Hesse"),
        ("Stuttgart", "Baden-Wurttemberg"),
        ("Cologne", "North Rhine-Westphalia"),
        ("Düsseldorf", "North Rhine-Westphalia"),
        ("Leipzig", "Saxony"),
    ],

    "GBR": [
        ("London", "England"),
        ("Manchester", "England"),
        ("Glasgow", "Scotland"),
        ("Edinburgh", "Scotland"),
        ("Cardiff", "Wales"),
        ("Birmingham", "England"),
        ("Liverpool", "England"),
        ("Bristol", "England"),
    ],

    "FRA": [
        ("Paris", "Île-de-France"),
        ("Lyon", "Auvergne-Rhône-Alpes"),
        ("Marseille", "Provence-Alpes-Côte d'Azur"),
        ("Bordeaux", "New Aquitaine"),
        ("Nantes", "Pays de la Loire"),
        ("Lille", "Hauts-de-France"),
    ],

    "CHN": [
        ("Beijing", "Beijing"),
        ("Shanghai", "Shanghai"),
        ("Guangzhou", "Guangdong"),
        ("Shenzhen", "Guangdong"),
        ("Chengdu", "Sichuan"),
        ("Wuhan", "Hubei"),
    ],

    "ESP": [
        ("Madrid", "Madrid"),
        ("Barcelona", "Catalonia"),
        ("Valencia", "Valencia"),
        ("Seville", "Andalusia"),
        ("Zaragoza", "Aragon"),
    ],

    "CAN": [
        ("Toronto", "Ontario"),
        ("Vancouver", "British Columbia"),
        ("Montreal", "Quebec"),
        ("Calgary", "Alberta"),
        ("Ottawa", "Ontario"),
    ],

    "JPN": [
        ("Tokyo", "Tokyo"),
        ("Osaka", "Osaka"),
        ("Kyoto", "Kyoto"),
        ("Nagoya", "Aichi"),
    ],

    "NLD": [
        ("Amsterdam", "North Holland"),
        ("Rotterdam", "South Holland"),
        ("Eindhoven", "North Brabant"),
        ("Utrecht", "Utrecht"),
    ],

    "BEL": [
        ("Brussels", "Brussels Capital"),
        ("Antwerp", "Flanders"),
        ("Ghent", "Flanders"),
        ("Liège", "Wallonia"),
    ],

    "PRT": [
        ("Lisbon", "Lisbon"),
        ("Porto", "Porto"),
        ("Braga", "Braga"),
        ("Coimbra", "Coimbra"),
    ],
}


customer_names_catalog = {
    "ITA": {
        "first_names": [
            "Alessandro", "Andrea", "Angelo", "Anna", "Antonio", "Nicolo",
            "Beatrice", "Chiara", "Davide", "Elena", "Federica",
            "Francesca", "Gabriele", "Giorgia", "Giulia", "Laura",
            "Leonardo", "Lorenzo", "Lorenza", "Luca", "Marco", "Maria",
            "Martina", "Matteo", "Michele", "Paolo", "Sara",
            "Simone", "Sofia", "Stefano", "Valentina", "Riccardo",
        ],
        "last_names": [
            "Rossi", "Russo", "Ferrari", "Esposito", "Bianchi",
            "Romano", "Colombo", "Ricci", "Marino", "Greco",
            "Bruno", "Gallo", "Conti", "De Luca", "Mancini",
            "Costa", "Giordano", "Rizzo", "Lombardi", "Moretti",
            "Barbieri", "Fontana", "Santoro", "Mariani", "Rinaldi",
            "Caruso", "Ferrara", "Galli", "Martini", "Leone",
        ],
    },

    "FRA": {
        "first_names": [
            "Adam", "Alexandre", "Alice", "Amelie", "Antoine",
            "Camille", "Chloe", "Emma", "Enzo", "Gabriel",
            "Hugo", "Ines", "Jules", "Lea", "Louis",
            "Lucas", "Manon", "Nathan", "Nicolas", "Noah",
            "Paul", "Pierre", "Sarah", "Thomas", "Theo",
            "Arthur", "Jade", "Juliette", "Mathis", "Sophie",
        ],
        "last_names": [
            "Martin", "Bernard", "Thomas", "Petit", "Robert",
            "Richard", "Durand", "Dubois", "Moreau", "Laurent",
            "Simon", "Michel", "Lefebvre", "Leroy", "Roux",
            "David", "Bertrand", "Morel", "Fournier", "Girard",
            "Bonnet", "Dupont", "Lambert", "Fontaine", "Rousseau",
            "Vincent", "Muller", "Lefevre", "Faure", "Andre",
        ],
    },

    "DEU": {
        "first_names": [
            "Alexander", "Anna", "Ben", "Charlotte", "David",
            "Elena", "Emilia", "Felix", "Finn", "Hannah",
            "Jonas", "Julia", "Leon", "Lena", "Lukas",
            "Marie", "Maximilian", "Mia", "Noah", "Paul",
            "Sophie", "Luca", "Emma", "Niklas", "Johanna",
            "Moritz", "Laura", "Tim", "Philipp", "Sarah",
        ],
        "last_names": [
            "Muller", "Schmidt", "Schneider", "Fischer", "Weber",
            "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann",
            "Schafer", "Koch", "Bauer", "Richter", "Klein",
            "Wolf", "Schroder", "Neumann", "Schwarz", "Zimmermann",
            "Braun", "Kruger", "Hofmann", "Hartmann", "Lange",
            "Schmitt", "Werner", "Schmitz", "Krause", "Meier",
        ],
    },

    "ESP": {
        "first_names": [
            "Alejandro", "Alba", "Adrian", "Ana", "Carlos",
            "Carmen", "Claudia", "Daniel", "David", "Elena",
            "Hugo", "Isabel", "Javier", "Lucia", "Manuel",
            "Maria", "Martin", "Pablo", "Paula", "Pedro",
            "Sergio", "Sofia", "Valeria", "Diego", "Jorge",
            "Mateo", "Irene", "Mario", "Sara", "Nuria",
        ],
        "last_names": [
            "Garcia", "Rodriguez", "Gonzalez", "Fernandez", "Lopez",
            "Martinez", "Sanchez", "Perez", "Gomez", "Martin",
            "Jimenez", "Ruiz", "Hernandez", "Diaz", "Moreno",
            "Alvarez", "Munoz", "Romero", "Alonso", "Gutierrez",
            "Navarro", "Torres", "Dominguez", "Vazquez", "Ramos",
            "Gil", "Ramirez", "Serrano", "Blanco", "Molina",
        ],
    },

    "PRT": {
        "first_names": [
            "Afonso", "Ana", "Andre", "Beatriz", "Bruno",
            "Carolina", "Diogo", "Duarte", "Francisco", "Ines",
            "Joana", "Joao", "Leonor", "Luis", "Mariana",
            "Marta", "Matilde", "Miguel", "Pedro", "Rafael",
            "Rodrigo", "Santiago", "Sofia", "Tiago", "Tomás",
            "Vasco", "Catarina", "Gabriel", "Rita", "Teresa",
        ],
        "last_names": [
            "Silva", "Santos", "Ferreira", "Pereira", "Oliveira",
            "Costa", "Rodrigues", "Martins", "Jesus", "Sousa",
            "Fernandes", "Goncalves", "Gomes", "Lopes", "Marques",
            "Alves", "Almeida", "Ribeiro", "Pinto", "Carvalho",
            "Teixeira", "Moreira", "Correia", "Mendes", "Nunes",
            "Soares", "Vieira", "Monteiro", "Cardoso", "Rocha",
        ],
    },

    "NLD": {
        "first_names": [
            "Anna", "Bram", "Daan", "Emma", "Eva",
            "Femke", "Finn", "Isa", "Jesse", "Julia",
            "Lars", "Lieke", "Lucas", "Luuk", "Maarten",
            "Mila", "Noah", "Sanne", "Sem", "Sophie",
            "Thomas", "Thijs", "Tim", "Tess", "Milan",
            "Lotte", "Ruben", "Sven", "Nina", "Jasper",
        ],
        "last_names": [
            "De Jong", "Jansen", "De Vries", "Van den Berg",
            "Van Dijk", "Bakker", "Janssen", "Visser", "Smit",
            "Meijer", "De Boer", "Mulder", "De Groot", "Bos",
            "Vos", "Peters", "Hendriks", "Van Leeuwen", "Dekker",
            "Brouwer", "De Wit", "Dijkstra", "Smits", "De Graaf",
            "Van der Meer", "Van der Linden", "Kok", "Jacobs",
            "De Haan", "Vermeer",
        ],
    },

    "BEL": {
        "first_names": [
            "Adam", "Alexandre", "Alice", "Amelie", "Arthur",
            "Camille", "Emma", "Eva", "Gabriel", "Hugo",
            "Jules", "Louis", "Lucas", "Louise", "Marie",
            "Mathis", "Nathan", "Noah", "Olivia", "Paul",
            "Thomas", "Victor", "Elise", "Juliette", "Liam",
            "Lina", "Milan", "Nina", "Simon", "Zoé",
        ],
        "last_names": [
            "Peeters", "Janssens", "Maes", "Jacobs", "Mertens",
            "Willems", "Claes", "Goossens", "Wouters", "De Smet",
            "Dubois", "Lambert", "Martin", "Dupont", "Simon",
            "Leclercq", "Dumont", "Lejeune", "Philippe", "Renard",
            "Michel", "Leroy", "Francois", "David", "Bertrand",
            "Thomas", "Mathieu", "Nicolas", "Laurent", "Robert",
        ],
    },

    "GBR": {
        "first_names": [
            "Amelia", "Arthur", "Charlotte", "Charlie", "Emily",
            "George", "Grace", "Harry", "Henry", "Isla",
            "Jack", "Jacob", "James", "Jessica", "Leo",
            "Lily", "Liam", "Logan", "Lucas", "Mia",
            "Oliver", "Olivia", "Oscar", "Poppy", "Sophie",
            "Thomas", "Theodore", "William", "Freya", "Ethan",
        ],
        "last_names": [
            "Smith", "Jones", "Taylor", "Brown", "Williams",
            "Wilson", "Johnson", "Davies", "Robinson", "Wright",
            "Thompson", "Evans", "Walker", "White", "Roberts",
            "Green", "Hall", "Thomas", "Clarke", "Jackson",
            "Wood", "Harris", "Edwards", "Turner", "Martin",
            "Cooper", "Hill", "Ward", "Morris", "Moore",
        ],
    },

    "USA": {
        "first_names": [
            "Aiden", "Alexander", "Ava", "Benjamin", "Charlotte",
            "Chloe", "Daniel", "Elijah", "Emily", "Emma",
            "Ethan", "Evelyn", "Harper", "Isabella", "Jack",
            "Jacob", "James", "Liam", "Logan", "Lucas",
            "Mason", "Mia", "Michael", "Noah", "Olivia",
            "Ryan", "Sophia", "William", "Amelia", "Henry",
        ],
        "last_names": [
            "Smith", "Johnson", "Williams", "Brown", "Jones",
            "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
            "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
            "Thomas", "Taylor", "Moore", "Jackson", "Martin",
            "Lee", "Perez", "Thompson", "White", "Harris",
            "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
        ],
    },

    "CAN": {
        "first_names": [
            "Aiden", "Amelia", "Benjamin", "Charlotte", "Chloe",
            "Ethan", "Emma", "Evelyn", "Gabriel", "Hannah",
            "Isabella", "Jacob", "James", "Liam", "Lily",
            "Lucas", "Mason", "Mia", "Noah", "Olivia",
            "Oliver", "Samuel", "Sofia", "William", "Ella",
            "Logan", "Nathan", "Emily", "Jack", "Leo",
        ],
        "last_names": [
            "Smith", "Brown", "Tremblay", "Martin", "Roy",
            "Wilson", "MacDonald", "Gagnon", "Johnson", "Taylor",
            "Cote", "Campbell", "Anderson", "Leblanc", "Lee",
            "Jones", "White", "Williams", "Bouchard", "Gauthier",
            "Morin", "Lavoie", "Fortin", "Gagne", "Ouellet",
            "Pelletier", "Baker", "Clark", "Young", "Miller",
        ],
    },

    "CHN": {
        "first_names": [
            "Bo", "Chen", "Fang", "Hao", "Hui",
            "Jia", "Jian", "Jie", "Jun", "Lei",
            "Li", "Lin", "Mei", "Min", "Ming",
            "Na", "Ping", "Qiang", "Tao", "Wei",
            "Wen", "Xiang", "Xin", "Yang", "Yi",
            "Ying", "Yong", "Yu", "Yue", "Zhen",
        ],
        "last_names": [
            "Wang", "Li", "Zhang", "Liu", "Chen",
            "Yang", "Huang", "Zhao", "Wu", "Zhou",
            "Xu", "Sun", "Ma", "Zhu", "Hu",
            "Guo", "He", "Gao", "Lin", "Luo",
            "Zheng", "Liang", "Song", "Xie", "Tang",
            "Han", "Feng", "Yu", "Dong", "Xiao",
        ],
    },

    "JPN": {
        "first_names": [
            "Akira", "Aoi", "Daiki", "Haruka", "Haruto",
            "Hinata", "Hiroshi", "Hina", "Itsuki", "Kaito",
            "Kenta", "Mei", "Ren", "Riku", "Sakura",
            "Satoshi", "Shota", "Sora", "Takumi", "Yui",
            "Yuma", "Yuki", "Yuna", "Yuto", "Aiko",
            "Ayaka", "Daichi", "Kenji", "Naoki", "Rina",
        ],
        "last_names": [
            "Sato", "Suzuki", "Takahashi", "Tanaka", "Watanabe",
            "Ito", "Yamamoto", "Nakamura", "Kobayashi", "Kato",
            "Yoshida", "Yamada", "Sasaki", "Yamaguchi", "Matsumoto",
            "Inoue", "Kimura", "Hayashi", "Shimizu", "Saito",
            "Yamazaki", "Mori", "Abe", "Ikeda", "Hashimoto",
            "Ishikawa", "Yamashita", "Ogawa", "Ishii", "Hasegawa",
        ],
    },
}

customers_per_country = {
    "USA": 650,
    "ITA": 450,
    "DEU": 350,
    "GBR": 350,
    "FRA": 270,
    "ESP": 250,
    "CAN": 180,
    "JPN": 160,
    "NLD": 140,
    "CHN": 200,
    "BEL": 120,
    "PRT": 120,
}

def generate_customers():
    customers = []

    seed = 2026
    generator = random.Random(seed)

    for country_code, number_of_customers in customers_per_country.items():

        names = customer_names_catalog[country_code]["first_names"]
        surnames = customer_names_catalog[country_code]["last_names"]
        cities = cities_catalog[country_code]

        for _ in range(number_of_customers):

            first_name = generator.choice(names)
            last_name = generator.choice(surnames)

            city, region = generator.choice(cities)

            customers.append((
                first_name,
                last_name,
                None,
                city,
                country_code,
                region
            ))

    email_counts = {}

    customers_with_emails = []

    for customer in customers:
        first_name = customer[0]
        last_name = customer[1]

        email_name = f"{first_name}.{last_name}".lower()
        email_name = email_name.replace(" ", ".").replace("'", "")

        if email_name in email_counts:
            email_counts[email_name] += 1
            email = f"{email_name}.{email_counts[email_name]}@example.com"
        else:
            email_counts[email_name] = 1
            email = f"{email_name}@example.com"

        customers_with_emails.append((
            first_name,
            last_name,
            email,
            customer[3],
            customer[4],
            customer[5]
        ))

    return customers_with_emails

# funzione che cerca la data del black friday per applicare sconto
def get_black_friday(year):
    november_calendar = calendar.monthcalendar(year, 11)

    thursdays = [
        week[calendar.THURSDAY]
        for week in november_calendar
        if week[calendar.THURSDAY] != 0
    ]

    fourth_thursday = thursdays[3]

    return date(year, 11, fourth_thursday + 1)


# funzione che calcola il prezzo scontato
def generate_sale_price(list_price, sale_date, rng):
    list_price = Decimal(str(list_price))

    black_friday = get_black_friday(sale_date.year)

    # La promozione dura venerdì, sabato e domenica.
    promotion_start = black_friday
    promotion_end = black_friday + timedelta(days=2)

    if promotion_start <= sale_date <= promotion_end:
        discount = rng.randint(10, 20)

    else:
        if rng.random() < 0.10:
            discount = rng.randint(5, 10)
        else:
            discount = 0

    final_price = list_price * (
        Decimal("1") - Decimal(discount) / Decimal("100")
    )

    final_price = final_price.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    return final_price, discount

# funzione che genera una vendita
def generate_sale(customers, inventory, rng, sale_date=None):
    if not customers:
        raise ValueError("Nessun cliente disponibile.")

    # Recupera i prodotti presenti nell'inventario
    # e i rispettivi prezzi di listino.
    products = {}

    for item in inventory:
        id_prodotto = item[1]
        prezzo_listino = item[3]

        products[id_prodotto] = prezzo_listino

    if not products:
        raise ValueError("Nessun prodotto presente nell'inventario.")

    # Sceglie cliente e prodotto.
    customer = rng.choice(customers)
    id_prodotto, prezzo_listino = rng.choice(
        list(products.items())
    )

    id_cliente = customer[0]

    # La quantità richiesta non dipende dal magazzino.
    quantita = rng.randint(1, 10)

    # Se la data è specificata, la conserva.
    # Serve per sostituire una vendita non soddisfacibile.
    if sale_date is None:
        total_days = (SALES_END_DATE - SALES_START_DATE).days

        giorni = rng.randint(0, total_days)

        data_vendita = SALES_START_DATE + timedelta(days=giorni)
    else:
        data_vendita = sale_date

    prezzo_unitario, sconto = generate_sale_price(
        prezzo_listino,
        data_vendita,
        rng
    )

    return (
        id_cliente,
        id_prodotto,
        data_vendita,
        quantita,
        prezzo_unitario
    )

# funzione che inserisce nuovi clienti nel database
def generate_new_customers(number_of_customers):
    customers = []

    generator = random.Random()

    country_codes = list(customer_names_catalog.keys())

    for _ in range(number_of_customers):

        country_code = generator.choice(country_codes)

        names = customer_names_catalog[country_code]["first_names"]
        surnames = customer_names_catalog[country_code]["last_names"]
        cities = cities_catalog[country_code]

        first_name = generator.choice(names)
        last_name = generator.choice(surnames)

        city, region = generator.choice(cities)

        customers.append((
            first_name,
            last_name,
            None,
            city,
            country_code,
            region
        ))

    email_counts = {}
    customers_with_emails = []

    for customer in customers:
        first_name = customer[0]
        last_name = customer[1]

        email_name = f"{first_name}.{last_name}".lower()
        email_name = email_name.replace(" ", ".").replace("'", "")

        if email_name in email_counts:
            email_counts[email_name] += 1
            email = (
                f"{email_name}.{email_counts[email_name]}"
                "@example.com"
            )
        else:
            email_counts[email_name] = 1
            email = f"{email_name}@example.com"

        customers_with_emails.append((
            first_name,
            last_name,
            email,
            customer[3],
            customer[4],
            customer[5]
        ))

    return customers_with_emails


def generate_product_cost(product_name, price):
    price = Decimal(str(price))

    seed = int(
        hashlib.sha256(
            product_name.encode()
        ).hexdigest(),
        16
    )

    generator = random.Random(seed)

    percentage = Decimal(
        str(generator.uniform(0.50, 0.75))
    )

    cost = price * percentage

    return cost.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )



