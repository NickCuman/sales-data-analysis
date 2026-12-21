# Sales Data Analysis & Business Intelligence
An end-to-end data analytics project integrating Python, PostgreSQL, SQL, and Power BI.

🇮🇹 [![Italiano](https://img.shields.io/badge/Italiano-README-263238?style=plastic)](README..pdf)

🇬🇧[![English](https://img.shields.io/badge/English-README_EN-1565C0?style=plastic)](README_EN.pdf)

## 1. Project Overview
This personal project aims to integrate Python, PostgreSQL, SQL, and Power BI into a single workflow, applying programming, database management, data analysis, and Business Intelligence skills in practice.

The project was developed entirely from scratch, starting with database design and data generation using Python, and progressing to SQL analysis and the creation of a Business Intelligence report.

The database was designed to represent a business environment involving customers, products, sales, warehouses, inventory, and geographical data. Its structure is intentionally simplified compared with a real business management system, while remaining sufficiently complex to support data generation, operational management, and meaningful analysis.

Starting from the data generated and stored in the database and the analyses developed in SQL, the project continues in Power BI, where I built a report and developed DAX measures to further explore and expand the previous analyses. The project resulted in a Power BI report consisting of five analytical pages, each designed to explore different aspects of sales performance through KPIs, trends, comparisons, rankings, and detailed analysis. In addition to the analytical component, I focused on the report's visual design, element layout, navigation, and interactions, aiming to make the pages consistent and intuitive to use.

## 2. Project Objectives
The project objectives cover the different development stages, from database design to the creation of the Power BI report.

- **Database design** — design and implement a relational database in PostgreSQL, defining table structures, relationships between entities, primary and foreign keys, and integrity constraints.


- **Python development and data generation** — develop Python scripts to generate data, populate the database, and manage simulated business operations, integrating Python with PostgreSQL.


- **Data analysis with SQL** — use SQL to verify data consistency, extract information, and develop analyses relating to sales, revenue, products, customers, warehouses, and performance trends over time.


- **Business Intelligence with Power BI** — create a five-page Power BI report to provide comprehensive, interactive, and in-depth analysis.


- **Workflow integration** — connect Python, PostgreSQL, SQL, and Power BI in a complete process, from database design through data analysis and visualization.

## 3. Technologies Used

- **Python** — used for data generation, management of simulated business operations, and interaction with the PostgreSQL database.


- **PostgreSQL** — used as the relational database management system, designed to store and organize the project's data.


- **SQL** — used to create and manage tables, validate data, and develop queries for business analysis.


- **Power BI** — used for data modeling, developing measures and calculations with DAX, and creating an interactive report consisting of five analytical pages.


## 4. Project Workflow
The project was developed through several stages, organized into a workflow connecting database design, data generation and management, SQL analysis, and Business Intelligence.

- **Database design** — definition of the relational structure and implementation in PostgreSQL.


- **Python development and database connection** — implementation of functions for connecting to, reading, and managing data.


- **Data generation** — creation of catalogs and automatic database population.


- **Sales generation and management** — initial loading and management of subsequent business operations.


- **SQL analysis** — data validation and development of analytical queries.


- **Business Intelligence** — data modeling, development of DAX measures, and creation of the Power BI report.

## 5. Repository Structure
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
The repository is organized into folders dedicated 
to the different project components: `data` contains 
the geographical files used for data generation, 
`python` includes the scripts for database 
management and population, `sql` contains the 
table creation and analysis scripts, while 
`powerBI` includes the report and its related 
graphical assets.

## 6. Database Design
The database was designed and implemented in 
`PostgreSQL`, defining a relational structure 
consisting of seven tables, organized to manage 
the project's different entities and their 
interactions.

### 6.1 Tables Structure
| **Table**                         | **Description**                                                                                             |
|:----------------------------------|:------------------------------------------------------------------------------------------------------------|
| `paesi (country)`                 | Contains countries, including an identifier, name, and ISO3 code.                                           |
| `regioni (regions)`               | Manages regions associated with their respective countries.                                                 |
| `clienti (customers)`             | Stores customers' personal, contact, and location details.                                                  |
| `prodotti (products)`             | Contains the product catalog, including category, price, and unit cost.                                     |
| `magazzini (warehouses)`          | Stores information about warehouses and their geographical locations.                                       |
| `vendite (sales)`                 | Records transactions, including customers, products, warehouses, dates, quantities, and applied prices.     |
| `inventario (inventory)`          | Manages available quantities and minimum stock levels for products in different warehouses.                 |

### 6.2 Relationships Between Tables

The relational model was defined through foreign keys (FKs), establishing links between the different entities:
- **regioni → paesi**
- **clienti → regioni**
- **magazzini → regioni**
- **vendite → clienti, prodotti, and magazzini**
- **inventario → magazzini and prodotti**

### 6.3 Constraints and Data Integrity

**Primary Key (PK)**: uniquely identifies records through primary keys, with identifiers automatically generated in the main tables.

**Foreign Key (FK)**: defines relationships between entities to ensure referential integrity.

**Composite primary key**: in the inventario table, the combination of id_magazzino and id_prodotto uniquely identifies each product–warehouse association.

**UNIQUE constraints**: used to ensure the uniqueness of values such as customer email addresses, country ISO codes, and names of specific entities.

**CHECK constraints**: implemented to ensure the validity of inserted values, preventing negative prices and costs, non-positive sales quantities, and negative inventory quantities or minimum stock levels.

## 7. Python Development and Data Management
### 7.1 Database Connection

The connection between Python and PostgreSQL was 
implemented using Psycopg 3, with dedicated 
management of configuration settings and access 
credentials. A .env file containing the variables 
required to connect to the database was used. 
The connection logic was centralized in the 
`database_connection.py` module, allowing it to be 
reused by the other project scripts.

### 7.2 Reading and Managing Geographical Data
The GeoNames files `countryInfo.txt` and 
`admin1CodesASCII.txt` were used to manage 
geographical data, providing information about 
countries and their respective regional 
subdivisions. A dedicated Python script, 
`read_geonames.py`, reads and processes these 
files, also handling the mapping between the 
ISO2 and ISO3 codes used to link geographical data. The resulting information is then integrated into the PostgreSQL database, populating the paesi and regioni tables and making it available for subsequent data generation and management operations.

### 7.3 Data Creation and Initial Database Population
Data generation was developed in Python through 
functions dedicated to creating catalogs and 
populating the database. Product categories and 
price and unit-cost ranges were defined, using 
value intervals within which the corresponding 
prices are generated. A catalog of warehouses 
distributed across different geographical 
locations was also created. Customer generation 
uses geographical data, first names, and surnames 
combined to create customer records associated 
with specific locations. The process also 
includes generating the product assortment for 
each warehouse and the corresponding initial 
inventory quantities, thereby defining product 
availability at each location. The developed 
functions manage data creation and insertion 
into the relevant PostgreSQL tables, automating 
database population and preparing the data 
required for subsequent sales simulations and 
analyses.

### 7.4 Sales Management and Simulation
Business operations management and simulation 
were developed through dedicated functions 
defined in the `main_functions.py` module and 
subsequently called by `main.py`, which serves as 
the entry point and manages the simulation through 
an interactive menu.

The system allows users to manually add new 
customers, record specific sales, simulate sales 
to existing customers, or generate new customers 
and their associated sales. These features manage 
business operations by combining manual entries 
and automatic generation.

Each recorded sale is associated with a customer, 
a product, and a warehouse, and includes the date, 
quantity sold, and actual applied price. The 
latter may differ from the catalog price depending 
on the discounts applied to the purchased product. 
Before a transaction is recorded, product 
availability in the selected warehouse is checked. If stock is insufficient, the purchase is not completed and the sale is not recorded. When a sale is successful, the available inventory quantities are updated accordingly.

## 8. SQL Analysis
SQL analysis was developed through queries 
dedicated to validating data quality and 
consistency and analyzing sales recorded in the 
PostgreSQL database.

### 8.1 Data Validation
The `01_verifica_dati.sql` file contains 10 
queries for performing initial database checks 
and analyzing data distribution. The checks 
include counting records in the main tables, 
identifying any zero or invalid inventory 
quantities, and verifying the correspondence 
between products and warehouses associated with 
inventory records. The time range of recorded 
sales and the distribution of customers by 
country are also analyzed.

### 8.2 Sales Analysis
The `02_analisi_vendite.sql` file contains 21 
queries for analyzing business data from different 
perspectives. The analyses include examining 
revenue and quantities sold over time, comparing 
years and months, calculating absolute and 
percentage changes, and creating rankings based 
on sales results. Product and category 
performance, revenue distribution by customer, 
warehouse, and country, and the relationship 
between geographical areas and product categories 
are also explored. A specific set of queries 
focuses on margin analysis at product, category, 
and country level, by comparing revenue with the 
costs of products sold. These analyses use 
various SQL features, including `JOINs`, `GROUP BY`, 
aggregate functions, `Common Table Expressions (CTEs)`, 
window functions such as `LAG()` and `RANK()`, and 
functions for extracting and processing temporal 
data.

## 9. Exploring Sales Performance
The final project stage focused on creating a 
Power BI report, with the aim of transforming 
the data collected and analyzed in SQL into 
interactive visualizations and tools for 
exploring business information.

The work included building the data model, 
defining DAX measures, designing visualizations, 
and organizing the report into five analytical 
pages. Navigation elements, interactive filters, 
and dynamic selection features were also developed 
to make data exploration easier.


### 9.1 Report Structure
The report consists of five pages, each designed to explore a specific area of analysis.

**1. Sales Performance – Executive Overview**

The introductory page provides an overall view of sales performance through KPIs covering the number of sales, quantities sold, revenue, and profit. It includes monthly revenue trends, Year-over-Year comparisons, and dynamic Top/Bottom rankings, with the option to select the number of items displayed. A filter panel allows users to interact with the data by year, country, and category.

**2. Product & Profitability**

This page explores profitability through KPIs for revenue, costs, profit, and percentage margin. The visualizations allow users to compare margins by category, identify the best-performing products in terms of profit and percentage margin, and analyze the relationship between costs and revenue by category.

**3. Geographic Sales Analysis**

Geographical analysis allows users to explore the sales performance of individual countries through interactive selection. The page includes a geographical map, monthly profit and sales trends, and a ranking of the regions with the highest revenue, providing insight into the geographical distribution of business activity.

**4. Product Details**

This page is dedicated to the detailed analysis of a single product selected through a filter. KPIs and positive and negative change indicators allow users to explore the product's performance and monitor its main business results.

**5. Customer Details**

This page allows users to select an individual customer and analyze their performance through KPIs and quarterly trend charts. It also includes an analysis of quantities purchased by product and a treemap showing revenue distribution by product category.

## 10. Installation and Configuration
This section describes the software requirements 
and the main steps needed to configure the working 
environment for the Sales Data Analysis & Intelligence
project.

### 10.1 Prerequisites
The following tools are required to use the project:

| Tool                 | Purpose                                                    |
|----------------------|------------------------------------------------------------|
| **Python**           | Running scripts and managing data                          |
| **PostgreSQL**       | Storing and managing the relational database               |
| **pgAdmin 4**        | Database administration through a graphical interface      |
| **Power BI Desktop** | Opening, viewing, and interacting with the Power BI report |

**Note:** Git is required only if you choose to 
clone the repository. Alternatively, you can 
download the project directly from GitHub as a 
ZIP archive.

### 10.2 Downloading the Repository
The project can be downloaded locally in two ways:

- **Cloning with Git**: This provides a copy of the repository while preserving its change history and connection to the original repository. 
 Command: `git clone <repository-url>`. Once cloning is complete, navigate to the project's root folder.


- **Downloading as a ZIP**: Alternatively, you can download the project's compressed archive directly:
  1. Open the GitHub repository page.
  2. Click the Code button.
  3. Select Download ZIP.
  4. Extract the archive to the desired location.


### 10.3 Installing Dependencies
To install the Python libraries required by the project, use the requirements.txt file located in the repository's root folder:
`pip install -r requirements.txt`

### 10.4 PostgreSQL Configuration
A working PostgreSQL installation is required, along with a dedicated database for the project, which can be created through pgAdmin 4 or using SQL.

Next, configure the database connection parameters used by the Python scripts, specifying the credentials and information required to establish the connection.


### 10.5 Database Initialization and Data Loading
After creating the PostgreSQL database and configuring the connection, proceed with table creation and data loading.

**1. Creating the database's tables**: Open pgAdmin4 and follow these steps:

1. Expand Servers → PostgreSQL → Databases.

2. Select the database dedicated to the project. 

3. Right-click the database and select Query Tool.

4. In the SQL editor, click Open File and select create_tables.sql, located in the project's sql folder.

5. Run the script by clicking the Execute button or pressing F5.

The script creates the database's seven tables and defines their primary keys, foreign keys, and integrity constraints.

After execution, check that no errors occurred and refresh Schemas → public → Tables to verify that all tables were created successfully.

**2. Initial data loading**: Once table creation is complete, run the Python scripts dedicated to populating the database. The procedure consists of an initial stage for loading geographical and business data, followed by a stage for loading the initial sales records.

**Important**: The initial loading scripts must be run in the order specified in the next section and must not be run again on a database that has already been populated.

### 10.6 Running the Scripts
After creating the seven PostgreSQL tables using create_tables.sql, run the Python scripts in the following order.

1. `setup_database.py` - Database initialization. 
 Run this first. It generates and inserts the initial data for geography, customers, products, warehouses, and inventory, preparing the database for subsequent operations.


2. `load_initial_sales.py` - Initial sales loading. Run this after `setup_database.py`. It generates and loads the initial sales records into the database, completing the data population process.


3. `main.py` - Business operations' simulation. Run this last, after the initial data loading is complete. It allows users to interact with the database through an operational menu that enables them to:

- Manually add new customers.

- Record specific sales.

- Simulate sales for existing customers.

- Simulate new customers and their associated sales.

These operations update the existing database without repeating the initial data loading process.

**Note:** The scripts must be run in the specified order. The first two prepare and populate the database, while main.py is used for subsequent business simulations.

## 11. Power BI Integration and Configuration
### 11.1 PostgreSQL Connection
To implement the Business Intelligence component, 
Power BI Desktop was connected directly to the 
PostgreSQL database created and populated as 
described in the previous project stages.

The connection was configured using the 
PostgreSQL connector available in Power BI Desktop, 
using `localhost` as the server and specifying the 
dedicated project database.

Once the connection was established, the tables 
required to build the relational model and develop 
the analyses were selected and imported.

### 11.2 Connection Mode: Import
The **Import** mode was selected for the connection between PostgreSQL and Power BI.

This choice was based on the relatively small database size and the lack of requirements for frequent or near-real-time updates.
This mode allows data to be imported into the Power BI model, leveraging its internal analytical engine to provide high performance when interacting with reports, visualizations, and filters. Imported data is updated through refresh operations, which allow changes made to the PostgreSQL database to be incorporated. Import mode was therefore the most suitable solution for the project's characteristics and objectives.

In contexts involving larger data volumes or more frequent update requirements, alternatives such as the following may be considered:

- **DirectQuery:** allows Power BI to query the PostgreSQL source directly, without importing all data into the model beforehand. Results may reflect changes in the database during subsequent queries, without guaranteeing instant updates.


- **Composite mode:** allows Import and DirectQuery tables to be combined, selecting the most appropriate mode according to the characteristics and update requirements of each data set.

The most appropriate connection mode depends on data volume, required update frequency, source performance, and the characteristics of the overall architecture.

### 11.3 Data Modeling
After importing the tables, the relational structure was created in Power BI, defining the relationships between the different entities in accordance with the organization of the PostgreSQL database.

Particular attention was also paid to creating supporting tables, including a table dedicated to collecting and organizing DAX measures, as well as tables automatically generated by Power BI when configuring parameters, which are used to manage certain report features dynamically. 
In this context, the `DimCalendario` table plays a key role: it is linked to the sales table and integrated into the model's relational structure. Its creation makes it possible to centralize and organize temporal information into different dimensions, such as year, quarter, month, and day. This provides a more structured and consistent approach to date management, facilitating the development of DAX measures and time-based analyses within the dashboards.

The overall organization provides a structured and functional model, facilitating relationship management and the development of analyses within the report.


### 11.4 Development and Validation of DAX Measures
Several measures were created using the _DAX (Data Analysis Expressions)_ language to develop analyses in Power BI.

DAX measures make it possible to calculate performance indicators and dynamically adapt results according to the filter context applied by the user, providing analytical insights through the report's different visualizations. The indicators developed include revenue, profit, revenue comparisons with the previous period, and number of sales.

To verify the accuracy of the results, comparisons were carried out between calculations performed using SQL queries and those obtained through DAX measures. This activity helped verify consistency between database querying and Power BI's analytical processing, contributing to the reliability of the indicators used in the dashboards.


### 11.5 Report Design and Interactivity
The report was designed to provide a clear, consistent, and intuitive interface, using a coherent visual style across its different pages.

Particular attention was paid to interactivity through filters, slicers, and interactions between visualizations, allowing users to explore data dynamically and investigate different analyses based on their selections.































































