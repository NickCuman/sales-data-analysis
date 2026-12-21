# Sales Data Analysis & Business Intelligence
Un progetto end-to-end di data analytics integrando Python, PostgreSQL, SQL e Power BI.

🇮🇹 [![Italiano](https://img.shields.io/badge/Italiano-README-263238?style=plastic)](README.pdf)

🇬🇧[![English](https://img.shields.io/badge/English-README_EN-1565C0?style=plastic)](README_EN.pdf)


## 1. Overview Progettuale

Questo progetto personale nasce con l'obiettivo di integrare Python, PostgreSQL, SQL e Power BI in un unico flusso di lavoro, mettendo in pratica competenze di programmazione, gestione dei database, analisi dei dati e Business Intelligence.

Il progetto è stato sviluppato interamente da zero, partendo dalla progettazione del database e dalla generazione dei dati tramite Python, fino alla realizzazione delle analisi SQL e del report di Business Intelligence.

Il database è stato progettato per rappresentare un contesto commerciale 
attraverso clienti, prodotti, vendite, magazzini, inventario e 
dati geografici. La struttura è volutamente semplificata rispetto a un sistema 
gestionale reale, privilegiando un modello sufficientemente articolato 
da consentire la generazione di dati, la gestione delle operazioni e lo 
sviluppo di analisi significative.

A partire dai dati generati e archiviati nel database e dalle analisi sviluppate 
in SQL, il progetto prosegue in Power BI, dove ho costruito un report e 
sviluppato misure DAX per approfondire e ampliare le analisi precedenti. 
Il progetto ha portato alla creazione di un report Power BI articolato in cinque pagine di analisi, ciascuna progettata per 
esplorare differenti aspetti delle performance commerciali attraverso KPI, trend, 
confronti, classifiche e analisi di dettaglio. Oltre alla componente analitica, 
ho curato la progettazione visiva del report, la disposizione degli elementi, 
la navigazione e le interazioni, cercando di rendere le pagine coerenti tra loro, 
intuitive da utilizzare e curate anche dal punto di vista estetico.

## 2. Obiettivi del Progetto
Gli obiettivi del progetto riguardano le diverse fasi di sviluppo, dalla progettazione del database alla realizzazione del report Power BI.

- **Progettazione del database** — progettare e implementare un database relazionale in PostgreSQL, definendo la struttura delle tabelle, le relazioni tra le entità, le chiavi primarie ed esterne e i vincoli di integrità.


- **Sviluppo Python e generazione dei dati** — sviluppare script Python per generare i dati, popolare il database e gestire le operazioni commerciali simulate, integrando Python con PostgreSQL.


- **Analisi dei dati con SQL** — utilizzare SQL per verificare la coerenza dei dati, estrarre informazioni e sviluppare analisi relative a vendite, ricavi, prodotti, clienti, magazzini e andamento delle performance nel tempo.


- **Business Intelligence con Power BI** — realizzare un report Power BI articolato in cinque pagine per offrire un'analisi completa, interattiva e approfondita.


- **Integrazione del flusso di lavoro** — collegare Python, PostgreSQL, SQL e Power BI in un processo completo, dalla progettazione del database fino all'analisi e alla visualizzazione dei dati.

## 3. Tecnologie Utilizzate

- **Python** — utilizzato per la generazione dei dati, la gestione delle operazioni commerciali simulate e l'interazione con il database PostgreSQL.


- **PostgreSQL** — utilizzato come sistema di gestione del database relazionale, progettato per archiviare e organizzare i dati del progetto.


- **SQL** — utilizzato per la creazione e la gestione delle tabelle, la verifica dei dati e lo sviluppo di query per le analisi commerciali.


- **Power BI** — utilizzato per la modellazione dei dati, lo sviluppo di misure e calcoli tramite DAX e la realizzazione di un report interattivo composto da cinque pagine di analisi.

## 4. Workflow del progetto
Il progetto è stato sviluppato attraverso diverse fasi, organizzate in un flusso di lavoro che collega la progettazione del database, la generazione e gestione dei dati, l'analisi SQL e la Business Intelligence.

- **Progettazione del database** — definizione della struttura relazionale e implementazione in PostgreSQL.


- **Sviluppo Python e collegamento al database** — realizzazione delle funzioni di connessione, lettura e gestione dei dati.


- **Generazione dei dati** — creazione dei cataloghi e popolamento automatico del database.


- **Generazione e gestione delle vendite** — caricamento iniziale e gestione delle successive operazioni commerciali.


- **Analisi SQL** — verifica dei dati e sviluppo di query analitiche.


- **Business Intelligence** — modellazione dei dati, sviluppo delle misure DAX e realizzazione del report Power BI.

## 5. Struttura del repository
```
Sales Project/
│
├── data/
│   ├── countryInfo.txt
│   └── admin1CodesASCII.txt
│
├── powerBI/
│   ├── immagini/
│   └── sales_report.pbix
│
├── python/
│   ├── data_generation.py
│   ├── database_connection.py
│   ├── database_operations.py
│   ├── load_initial_sales.py
│   ├── main.py
│   ├── main_functions.py
│   ├── read_geonames.py
│   └── setup_database.py
│
├── sql/
│   ├── create_tables.sql
│   ├── 01_verifica_dati.sql
│   ├── 02_analisi_vendite.sql
│   └── test_database.sql
│
├── .env.example
├── .gitignore
├── README.md
├── README_EN.md
└── requirements.txt
```
Il repository è organizzato in cartelle dedicate alle 
diverse componenti del progetto: `data` contiene i file 
geografici utilizzati per la generazione dei dati, 
`python` raccoglie gli script per la gestione e il 
popolamento del database, `sql` contiene gli script per 
la creazione delle tabelle e le analisi, mentre `powerBI` 
include il report e le relative risorse grafiche.

## 6. Progettazione del Database
Il database è stato progettato e realizzato in `PostgreSQL`, definendo una struttura relazionale composta da sette tabelle, organizzate per gestire le diverse entità del progetto e le relative interazioni.

### 6.1 Struttura delle tabelle
| **Tabella** | **Descrizione**                                                                                      |
|:---|:-----------------------------------------------------------------------------------------------------|
| `paesi` | Contiene i Paesi, con identificativo, nome e codice ISO3.                                            |
| `regioni` | Gestisce le regioni associate ai rispettivi Paesi.                                                   |
| `clienti` | Raccoglie i dati anagrafici, di contatto e di localizzazione dei clienti.                            |
| `prodotti` | Contiene il catalogo prodotti, con categoria, prezzo e costo unitario.                               |
| `magazzini` | Raccoglie le informazioni relative ai magazzini e alla loro localizzazione geografica.               |
| `vendite` | Registra le transazioni, includendo clienti, prodotti, magazzini, date, quantità e prezzi applicati. |
| `inventario` | Gestisce le quantità disponibili e le scorte minime dei prodotti nei diversi magazzini.              |

### 6.2 Relazioni tra le tabelle

Il modello relazionale è stato definito attraverso chiavi esterne (FK), definendo i collegamenti tra le diverse entità:

**regioni → paesi**

**clienti → regioni**

**magazzini → regioni**

**vendite → clienti, prodotti e magazzini**

**inventario → magazzini e prodotti**

### 6.3 Vincoli e integrità dei dati

**Primary Key (PK)**: identificazione univoca dei record attraverso chiavi primarie, con generazione automatica degli identificativi nelle tabelle principali.

**Foreign Key (FK)**: definizione dei collegamenti tra le entità per garantire l'integrità referenziale.

**Chiave primaria composta**: nella tabella inventario, combinazione di id_magazzino e id_prodotto per identificare univocamente ogni associazione prodotto-magazzino.

**Vincoli UNIQUE**: utilizzati per garantire l'unicità di valori quali email dei clienti, codici ISO dei Paesi e nomi di specifiche entità.

**Vincoli CHECK**: implementati per garantire la validità dei valori inseriti, impedendo prezzi e costi negativi, quantità di vendita non positive e quantità di inventario o scorte minime negative.

## 7. Sviluppo Python e gestione dei dati
### 7.1 Connessione al database 
La connessione tra Python e PostgreSQL è stata implementata utilizzando Psycopg 3, con una gestione dedicata delle configurazioni e delle credenziali di accesso. 
Infatti, è stato utilizzato un file .env contenente le variabili necessarie al collegamento al database. 
La logica di connessione è stata centralizzata nel 
modulo `database_connection.py`, consentendone il 
riutilizzo negli altri script del progetto.

### 7.2 Lettura e gestione dati geografici
Per la gestione dei dati geografici sono stati utilizzati i file `countryInfo.txt` e `admin1CodesASCII.txt` di GeoNames, dai quali vengono ricavate le informazioni relative ai Paesi e alle rispettive suddivisioni regionali. Attraverso uno script Python dedicato, `read_geonames.py`, i file vengono letti ed elaborati, gestendo anche la corrispondenza tra i codici ISO2 e ISO3 utilizzati per collegare i dati geografici. Le informazioni ottenute vengono successivamente integrate nel database PostgreSQL, popolando le tabelle paesi e regioni e rendendole disponibili per le successive operazioni di generazione e gestione dei dati.

### 7.3 Creazione dati e popolamento iniziale del database
La generazione dei dati è stata sviluppata in Python attraverso funzioni dedicate alla creazione dei cataloghi e al popolamento del database. Per i prodotti sono state definite categorie e fasce di prezzo e costo unitario, utilizzando intervalli di valori all'interno dei quali vengono generati i relativi prezzi. È stato inoltre creato un catalogo di magazzini distribuiti in diverse località geografiche. Per la generazione dei clienti sono stati utilizzati dati geografici, nomi e cognomi, combinati per creare anagrafiche associate a specifiche localizzazioni.
Il processo comprende inoltre la generazione dell'assortimento dei prodotti per ciascun magazzino e delle relative quantità iniziali di inventario, definendo così la disponibilità dei prodotti nelle diverse sedi. Le funzioni sviluppate gestiscono la creazione dei dati e il loro inserimento nelle rispettive tabelle PostgreSQL, automatizzando il popolamento del database e predisponendo i dati necessari alle successive simulazioni di vendita e analisi.

### 7.4 Gestione e simulazione delle vendite
La gestione e la simulazione delle operazioni commerciali sono state sviluppate attraverso funzioni dedicate, definite nel modulo `main_functions.py` e successivamente richiamate dal file `main.py`, che rappresenta il punto di accesso e di gestione della simulazione attraverso un menu interattivo.

Il sistema consente di inserire manualmente nuovi clienti, registrare vendite specifiche, simulare vendite a clienti esistenti oppure generare nuovi clienti e relative vendite. Le diverse funzionalità permettono di gestire le operazioni commerciali combinando inserimenti manuali e generazione automatica.

Ogni vendita registrata viene associata a un cliente, un prodotto e un magazzino, includendo la data, la quantità venduta e il prezzo effettivo applicato. Quest'ultimo può variare rispetto al prezzo di catalogo in funzione degli sconti applicati al prodotto acquistato.
Prima di registrare una transazione viene verificata la disponibilità del prodotto nel magazzino selezionato. In caso di scorte insufficienti, l'acquisto non viene completato e la vendita non viene registrata. Quando la vendita va a buon fine, le quantità disponibili in inventario vengono aggiornate di conseguenza.

## 8. Analisi SQL
L'attività di analisi SQL è stata sviluppata attraverso query dedicate alla verifica della qualità e della coerenza dei dati e all'analisi delle vendite registrate nel database PostgreSQL.

### 8.1 Verifica dei dati
Nel file `01_verifica_dati.sql` sono state sviluppate 
10 query per effettuare verifiche iniziali sul database 
e analizzare la distribuzione dei dati. I controlli 
comprendono il conteggio dei record nelle principali 
tabelle, l'individuazione di eventuali quantità di 
inventario nulle o non valide e la verifica della 
corrispondenza tra i prodotti e i magazzini associati 
alle righe di inventario. Sono inoltre analizzati 
l'intervallo temporale delle vendite registrate e la 
distribuzione dei clienti per Paese.

### 8.2 Analisi delle vendite
Nel file `02_analisi_vendite.sql` sono state sviluppate 21 query per analizzare i dati commerciali da diverse prospettive.
Le analisi comprendono lo studio dell'andamento del fatturato e delle quantità vendute nel tempo, con confronti tra anni e mesi, calcolo delle variazioni assolute e percentuali e classifiche basate sui risultati di vendita. Sono inoltre approfondite le performance di prodotti e categorie, la distribuzione del fatturato per cliente, magazzino e Paese e le relazioni tra dimensione geografica e categorie di prodotto.
Una parte specifica delle query è dedicata all'analisi dei margini, calcolati a livello di prodotto, categoria e Paese, attraverso il confronto tra fatturato e costi dei prodotti venduti.
Per realizzare queste analisi sono state utilizzate diverse funzionalità SQL, tra cui JOIN, GROUP BY, funzioni di aggregazione, Common Table Expressions (CTE), funzioni finestra come LAG() e RANK() e funzioni per l'estrazione e l'elaborazione dei dati temporali.

## 9. Esplorazione delle performance commerciali
La fase finale del progetto è stata dedicata alla realizzazione di un report Power BI, con l'obiettivo di trasformare i dati raccolti e analizzati in SQL in visualizzazioni interattive e strumenti di esplorazione delle informazioni commerciali.

Il lavoro ha compreso la costruzione del modello dati, la definizione delle misure DAX, la progettazione delle visualizzazioni e l'organizzazione del report in cinque pagine di analisi. Sono stati inoltre sviluppati elementi di navigazione, filtri interattivi e funzionalità di selezione dinamica per facilitare l'esplorazione dei dati.

### 9.1 Struttura del Report
Il report è articolato in cinque pagine, ciascuna progettata per approfondire una specifica area di analisi.

**1. Sales Performance – Executive Overview**

La pagina introduttiva offre una panoramica generale delle performance di vendita attraverso KPI relativi al numero di vendite, quantità vendute, fatturato e profitto. Comprende l'andamento mensile del fatturato, il confronto Year over Year e classifiche dinamiche Top/Bottom, con possibilità di selezionare il numero di elementi da visualizzare. Un pannello di filtri consente di interagire con i dati per anno, Paese e categoria.

**2. Product & Profitability**

La pagina approfondisce la profittabilità attraverso KPI di fatturato, costi, profitto e margine percentuale. Le visualizzazioni permettono di confrontare i margini per categoria, individuare i prodotti più performanti in termini di profitto e margine percentuale e analizzare il rapporto tra costi e fatturato per categoria.

**3. Geographic Sales Analysis**

L'analisi geografica consente di esplorare le performance commerciali dei singoli Paesi attraverso una selezione interattiva. La pagina integra una mappa geografica, l'andamento mensile di profitto e vendite e una classifica delle regioni con il maggior fatturato, offrendo un approfondimento sulla distribuzione territoriale delle attività commerciali.

**4. Product Details**

La pagina è dedicata all'analisi dettagliata di un singolo prodotto selezionato tramite un filtro. Attraverso KPI e indicatori di variazione positivi e negativi, permette di approfondire le performance del prodotto e monitorarne i principali risultati commerciali.

**5. Customer Details**

La pagina consente di selezionare un singolo cliente e analizzarne le performance attraverso KPI e grafici temporali con andamento trimestrale. Include inoltre l'analisi delle quantità acquistate per prodotto e una treemap che rappresenta la distribuzione del fatturato per categoria di prodotto.

## 10. Installazione e Configurazione
Questa sezione descrive i requisiti software e le principali operazioni necessarie per configurare l'ambiente di lavoro del progetto Sales Data Analysis & Business Intelligence.

### 10.1 Prerequisiti
Per utilizzare il progetto sono necessari i seguenti strumenti:

| Strumento            | Utilizzo                                                     |
|----------------------|--------------------------------------------------------------|
| **Python**           | Esecuzione degli script e gestione dei dati                  |
| **PostgreSQL**       | Archiviazione e gestione del database relazionale            |
| **pgAdmin 4**        | Amministrazione del database tramite interfaccia grafica     |
| **Power BI Desktop** | Apertura, consultazione e interazione con il report Power BI |

**Nota:** Git è necessario esclusivamente per chi sceglie di clonare il repository. In alternativa, è possibile scaricare il progetto direttamente in formato ZIP da GitHub.

### 10.2 Download del repository
Il progetto può essere scaricato localmente in due modalità:

- **Clonazione tramite Git**: Consente di ottenere una copia del repository mantenendo la cronologia delle modifiche e il collegamento al repository originale.
 Comando: `git clone <repository-url>`. Una volta completata la clonazione, accedere alla cartella principale del progetto.


- **Download tramite ZIP**: In alternativa, è possibile scaricare direttamente un archivio compresso del progetto:
  1. Accedere alla pagina del repository GitHub.
  2. Cliccare sul pulsante Code.
  3. Selezionare Download ZIP.
  4. Estrarre l'archivio nella posizione desiderata.


### 10.3 Installazione delle dipendenze
Per installare le librerie Python necessarie al progetto, utilizzare il file requirements.txt dalla cartella principale del repository:
`pip install -r requirements.txt`

### 10.4 Configurazione PostgreSQL

È necessario disporre di un'installazione PostgreSQL funzionante e creare un database dedicato al progetto attraverso pgAdmin 4 o tramite SQL.

Successivamente, configurare i parametri di connessione al database utilizzati dagli script Python, specificando le credenziali e le informazioni necessarie per stabilire il collegamento.

### 10.5 Inizializzazione e caricamento dei dati

Dopo aver creato il database PostgreSQL e configurato la connessione, procedere con la creazione delle tabelle e il caricamento dei dati.

**1. Creazione delle tabelle**: Aprire pgAdmin 4 e seguire questi passaggi:

1. Espandere Servers → PostgreSQL → Databases.

2. Selezionare il database dedicato al progetto.

3. Cliccare con il tasto destro sul database e selezionare Query Tool.

4. Nell'editor SQL, cliccare su Open File e selezionare il file create_tables.sql, disponibile nella cartella sql del progetto.

5. Eseguire lo script cliccando sul pulsante Execute oppure premendo F5.

Lo script crea le sette tabelle del database e definisce le relative chiavi primarie, chiavi esterne e vincoli di integrità.

Al termine dell'esecuzione, verificare che non siano presenti errori e aggiornare la sezione Schemas → public → Tables per controllare che tutte le tabelle siano state create correttamente.

**2. Caricamento iniziale dei dati**: Una volta completata la creazione delle tabelle, procedere con l'esecuzione degli script Python dedicati al popolamento del database. La procedura prevede una prima fase di inizializzazione dei dati geografici e commerciali e una successiva fase di caricamento delle vendite iniziali.

**Importante:** gli script di caricamento iniziale devono essere eseguiti nell'ordine indicato nella sezione successiva e non devono essere ripetuti su un database già popolato.

### 10.6 Esecuzione degli script
Dopo aver creato le sette tabelle PostgreSQL tramite create_tables.sql, eseguire gli script Python nell'ordine indicato di seguito.

1. `setup_database.py` – Inizializzazione del database.
Da eseguire per primo. Si occupa di generare e inserire i dati iniziali relativi a geografia, clienti, prodotti, magazzini e inventario, predisponendo il database per le successive operazioni.


2. `load_initial_sales.py` – Caricamento delle vendite iniziali. Da eseguire dopo setup_database.py. Si occupa di generare e caricare nel database le vendite iniziali, completando la fase di popolamento dei dati.


3. `main.py` – Simulazione delle operazioni commerciali. Da eseguire per ultimo, dopo aver completato il caricamento iniziale. Consente di interagire con il database attraverso un menu operativo che permette di:

- Inserire nuovi clienti manualmente.

- Registrare vendite specifiche.

- Simulare vendite per clienti esistenti.

- Simulare nuovi clienti e relative vendite.

Le operazioni aggiornano il database esistente, senza ripetere il caricamento iniziale dei dati.

**Nota:** gli script devono essere eseguiti nell'ordine indicato. I primi due servono a predisporre e popolare il database, mentre main.py viene utilizzato per le successive simulazioni commerciali.

## 11. Integrazione e configurazione Power BI
### 11.1 Connessione a PostgreSQL
Per realizzare la componente di Business Intelligence, 
Power BI Desktop è stato collegato direttamente al 
database PostgreSQL creato e popolato come descritto 
nelle fasi precedenti del progetto.

La connessione è stata configurata attraverso il 
connettore PostgreSQL disponibile in Power BI Desktop, 
utilizzando `localhost` come server e specificando il 
database dedicato al progetto.

Una volta stabilita la connessione, sono state 
selezionate e importate le tabelle necessarie 
alla costruzione del modello relazionale e allo 
sviluppo delle analisi.

### 11.2 Modalità di connessione: Import
Per il collegamento tra PostgreSQL e Power BI è stata scelta la modalità **Import**.

La scelta è stata dettata dalle dimensioni contenute del database e dall'assenza di esigenze di aggiornamento frequente o quasi in tempo reale.

Questa modalità consente di importare i dati nel modello Power BI, sfruttando il motore analitico interno per garantire prestazioni elevate durante l'interazione con report, visualizzazioni e filtri.
I dati importati vengono aggiornati attraverso operazioni di refresh, che consentono di recepire le eventuali modifiche apportate al database PostgreSQL.
La modalità Import è risultata quindi la soluzione più adatta alle caratteristiche e agli obiettivi del progetto.

In contesti caratterizzati da volumi di dati più elevati o da esigenze di aggiornamento più frequente, possono essere valutate alternative come:

- **DirectQuery:** permette a Power BI di interrogare direttamente la sorgente PostgreSQL, senza importare preventivamente tutti i dati nel modello. I risultati possono riflettere le modifiche presenti nel database alle successive interrogazioni, senza garantire un aggiornamento istantaneo.


- **Modalità composita:** consente di combinare tabelle in Import e tabelle in DirectQuery, scegliendo la modalità più appropriata in base alle caratteristiche e alle necessità di aggiornamento dei singoli dati.

La scelta della modalità di connessione più appropriata dipende dal volume dei dati, dalla frequenza di aggiornamento richiesta, dalle prestazioni della sorgente e dalle caratteristiche dell'architettura complessiva.

### 11.3 Modellazione dei dati
Dopo l'importazione delle tabelle, è stata realizzata la struttura relazionale all'interno di Power BI, definendo le relazioni tra le diverse entità nel rispetto dell'organizzazione del database `PostgreSQL`.

Particolare attenzione è stata dedicata anche alla creazione di tabelle di supporto, tra cui una tabella dedicata alla raccolta e all'organizzazione delle misure DAX e le tabelle generate automaticamente da Power BI durante la configurazione dei parametri, utilizzate per gestire dinamicamente alcune funzionalità del report.
In questo contesto, un ruolo fondamentale è svolto dalla tabella `DimCalendario`, collegata alla tabella delle vendite e integrata nella struttura relazionale del modello. La sua realizzazione permette di centralizzare e organizzare le informazioni temporali, articolandole in diverse dimensioni, come anno, trimestre, mese e giorno. In questo modo, la gestione delle date risulta più strutturata e coerente, facilitando lo sviluppo delle misure DAX e delle analisi temporali all'interno delle dashboard.

L'organizzazione complessiva consente di ottenere una struttura ordinata e funzionale, facilitando la gestione delle relazioni e lo sviluppo delle analisi all'interno del report.

### 11.4 Sviluppo e validazione delle misure DAX
Per sviluppare le analisi all'interno di Power BI sono 
state create diverse misure utilizzando il linguaggio 
_DAX (Data Analysis Expressions)_.

Le misure DAX consentono di elaborare gli indicatori di 
performance e di adattare dinamicamente i risultati in 
funzione del contesto di filtro applicato dall'utente, 
permettendo di ottenere informazioni analitiche 
attraverso le diverse visualizzazioni del report. 
Tra gli indicatori sviluppati rientrano quelli 
relativi al fatturato, al profitto, al confronto del 
fatturato con il periodo precedente e al numero di 
vendite.

Per verificare la correttezza dei risultati ottenuti, 
sono stati effettuati confronti tra le elaborazioni 
realizzate tramite query SQL e quelle ottenute attraverso 
le misure DAX. Questa attività ha permesso di verificare 
la coerenza dei risultati tra il livello di interrogazione 
del database e quello di elaborazione analitica di Power BI, 
contribuendo a garantire l'affidabilità degli indicatori 
utilizzati nelle dashboard.

### 11.5 Progettazione e interattività del report
La progettazione del report è stata orientata alla 
realizzazione di un'interfaccia chiara, uniforme e 
intuitiva, attraverso uno stile grafico coerente tra 
le diverse pagine.

Particolare attenzione è stata dedicata 
all'interattività, mediante l'utilizzo di filtri, 
slicer e interazioni tra le visualizzazioni, 
consentendo di esplorare i dati in modo dinamico e 
approfondire le diverse analisi in base alle selezioni 
effettuate dall'utente.













