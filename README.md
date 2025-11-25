# 🏅 Olympic Data Analytics: End-to-End Azure Pipeline

![Azure](https://img.shields.io/badge/Azure-007FFF?style=for-the-badge&logo=microsoft-azure&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=power-bi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📖 Project Overview
This project implements a modern **End-to-End Data Engineering** solution to analyze 120 years of Olympic history (Athens 1896 - Rio 2016). It leverages the **Azure Cloud Ecosystem** to ingest, transform, and visualize data, providing insights into country performance, athlete dominance, and gender evolution in sports.

**Key Features:**
*   **Ingestion**: Automated data movement from local/raw sources to Azure Data Lake Gen2 using **Azure Data Factory**.
*   **Transformation**: PySpark processing in **Azure Databricks** following the Medallion Architecture (Bronze -> Silver -> Gold).
*   **Warehousing**: Serverless SQL analytics using **Azure Synapse Analytics**.
*   **Visualization**: Interactive, dark-mode dashboard built in **Power BI**.
*   **IaC**: Infrastructure deployed via **Terraform**.

---

## 🏗️ Architecture
The solution follows a Lakehouse architecture pattern:

```mermaid
graph LR
    A["Raw Data (CSV)"] -->|Ingest| B["ADLS Gen2 (Bronze)"]
    B -->|"Clean & Standardize"| C["Databricks (Silver)"]
    C -->|"Aggregate & Enrich"| D["Databricks (Gold)"]
    D -->|Serve| E["Synapse Analytics (Serverless SQL)"]
    E -->|Visualize| F["Power BI Dashboard"]
    
    subgraph Orchestration
    G["Azure Data Factory"] -->|Trigger| C
    G -->|Trigger| D
    end
```

---

## 📊 Dashboard Visuals

### 1. Executive Summary
*A high-level view of global participation and key metrics.*
![Executive Summary](screenshots/dashboard_page1.png)

### 2. Country Dominance
*Deep dive into medal tallies by nation and sport.*
![Country Dominance](screenshots/dashboard_page2.png)

### 3. Athlete Legends & Gender Equity
*Analysis of individual top performers and the rise of female participation.*
![Athlete Legends](screenshots/dashboard_page3.png)

---

## 🛠️ Tech Stack
*   **Cloud Provider**: Microsoft Azure
*   **Orchestration**: Azure Data Factory (ADF)
*   **Storage**: Azure Data Lake Storage Gen2 (ADLS)
*   **Compute**: Azure Databricks (PySpark)
*   **Serving**: Azure Synapse Analytics (Serverless SQL Pool)
*   **Visualization**: Microsoft Power BI
*   **Infrastructure as Code**: Terraform

---

## 🚀 How to Run

### 1. Infrastructure Setup
Deploy the Azure resources using Terraform:
```bash
cd infrastructure
terraform init
terraform apply
```

### 2. Data Pipeline
1.  **Configuration**:
    *   Open `notebooks/1_ingest_bronze.py`, `notebooks/2_transform_silver.py`, and `notebooks/3_aggregate_gold.py`.
    *   Find the line: `spark.conf.set("fs.azure.account.key...", "<YOUR_ACCESS_KEY>")`.
    *   Replace `<YOUR_ACCESS_KEY>` with your actual Azure Storage Account Key.
2.  Upload `athlete_events.csv` and `noc_regions.csv` to the `raw` container in ADLS.
3.  Trigger the `pipeline_olympic_etl` in Azure Data Factory.
4.  Monitor the run in ADF Monitor.

### 3. Database Setup
Run the SQL script in Synapse Studio to create the External Tables:
```sql
-- Run contents of sql/create_tables.sql
```

### 4. Visualization
Open `Olympic_Analytics_Dashboard.pbix` in Power BI Desktop and point it to your Synapse Serverless SQL endpoint.

---

## 📂 Project Structure
```
├── data/               # Raw CSV files (excluded from git)
├── infrastructure/     # Terraform scripts for Azure resources
├── notebooks/          # Databricks PySpark notebooks (Bronze, Silver, Gold)
├── pipelines/          # ADF Pipeline JSON definitions
├── sql/                # SQL DDL scripts for Synapse
└── README.md           # Project documentation
```
