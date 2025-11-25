# Detailed Deployment Guide: Olympic Data Analytics Project

This document provides a complete, step-by-step walkthrough for setting up and running the project. It assumes you are starting from scratch.

---

## Phase 1: Account Creation & Prerequisites

Before running any code, you need the following accounts:

### 1. Microsoft Account
*   **What it is**: Your identity for all Microsoft services.
*   **Action**: If you don't have one (e.g., @outlook.com, @hotmail.com), create one at [account.microsoft.com](https://account.microsoft.com).

### 2. Azure Account (The Cloud Platform)
*   **What it is**: Where all your resources (servers, databases) will live.
*   **Action**:
    1.  Go to [azure.microsoft.com/free](https://azure.microsoft.com/free).
    2.  Click **Start free**.
    3.  Sign in with your Microsoft Account.
    4.  You will need to verify your identity with a phone number and a credit card (for identity verification, you won't be charged if you stay within free limits, but this project uses services like Databricks and Synapse which *will* incur small costs after the free credit is used).
    5.  **Important**: This project creates resources that cost money. Remember to **delete the Resource Group** when you are done to stop charges.

### 3. Power BI Account
*   **What it is**: Required to publish reports to the web.
*   **Action**:
    *   You can use **Power BI Desktop** (free) without an account to build and view reports locally.
    *   To publish, you need a work or school email address (personal emails like gmail/outlook often don't work for the Power BI Service free trial).
    *   *Recommendation*: Stick to Power BI Desktop for this project.

---

## Phase 2: Software Installation

Install these tools on your local computer (Windows):

1.  **Visual Studio Code (VS Code)**: [Download here](https://code.visualstudio.com/).
2.  **Azure CLI**: [Download here](https://docs.microsoft.com/en-us/cli/azure/install-azure-cli-windows).
    *   After install, open a terminal (Command Prompt or PowerShell) and type `az --version` to verify.
3.  **Terraform**: [Download here](https://www.terraform.io/downloads).
    *   Download the Windows binary.
    *   Extract `terraform.exe` to a folder (e.g., `C:\Terraform`).
    *   Add that folder to your System PATH environment variable.
    *   Type `terraform -version` in a new terminal to verify.
4.  **Power BI Desktop**: [Download here](https://powerbi.microsoft.com/desktop/).

---

## Phase 3: Infrastructure Deployment

Now we use the code I provided to build the "Virtual Data Center".

1.  **Open the Project**:
    *   Open VS Code.
    *   File -> Open Folder -> Select `C:\Users\Nikhil Balaji\Desktop\Olympic Data Analytics Project`.

2.  **Login to Azure**:
    *   Open the Terminal in VS Code (`Ctrl + ~`).
    *   Run: `az login`.
    *   A browser window will open. Sign in with your Azure account.

3.  **Run Terraform**:
    *   Navigate to the infrastructure folder:
        ```powershell
        cd infrastructure
        ```
    *   Initialize Terraform (downloads plugins):
        ```powershell
        terraform init
        ```
    *   Preview the changes:
        ```powershell
        terraform plan -out=tfplan
        ```
        *   *It will ask for a `sql_password`. Type a strong password (e.g., `P@ssw0rd1234!`) and remember it!*
    *   Apply the changes (builds the resources):
        ```powershell
        terraform apply tfplan
        ```
    *   **Wait**: This takes 5-10 minutes.
    *   **Success**: You should see "Apply complete!". Note the names of the resources outputted (or check the Azure Portal).

---

## Phase 4: Data Upload

1.  **Go to Azure Portal**: [portal.azure.com](https://portal.azure.com).
2.  **Find your Storage Account**:
    *   Search for "Storage accounts".
    *   Click the one named `adlsolympicdata001` (or similar).
3.  **Upload Files**:
    *   Go to **Containers** (on the left menu).
    *   Click on the **bronze** container.
    *   Click **Upload**.
    *   Browse to your local project folder: `data/raw/`.
    *   Select `athlete_events.csv` and `noc_regions.csv`.
    *   Click **Upload**.

---

## Phase 5: Databricks Configuration

1.  **Launch Databricks**:
    *   In Azure Portal, search for "Azure Databricks".
    *   Click your workspace (`dbw-olympic-analytics`).
    *   Click **Launch Workspace**.
2.  **Create a Cluster**:
    *   On the left sidebar, click **Compute**.
    *   Click **Create compute**.
    *   Name: `OlympicCluster`.
    *   Databricks Runtime: Select a Standard runtime (e.g., `12.2 LTS`).
    *   Node type: Select `Standard_DS3_v2` (or similar small size).
    *   **Important**: Under "Advanced Options" -> "Spark Config", you usually don't need to change anything if you are the Admin, as "Credential Passthrough" is often enabled by default on standard clusters for the user who created it.
    *   Click **Create compute**. Wait for it to start (green circle).
3.  **Import Notebooks**:
    *   Click **Workspace** on the left.
    *   Right-click inside your user folder -> **Import**.
    *   Select **File**.
    *   Browse to `notebooks/1_ingest_bronze.py` (and the other 2 notebooks).
    *   Click **Import**.
4.  **Update Storage Account Name**:
    *   Open each notebook.
    *   Look for code like: `abfss://bronze@<storage_account>.dfs.core.windows.net/`.
    *   Replace `<storage_account>` with your actual storage account name (e.g., `adlsolympicdata001`).

---

## Phase 6: Run the Pipeline (ADF)

1.  **Open Data Factory**:
    *   In Azure Portal, search for "Data factories".
    *   Click your ADF (`adf-olympic-analytics`).
    *   Click **Launch Studio**.
2.  **Link Databricks**:
    *   Go to **Manage** (toolbox icon on left) -> **Linked services**.
    *   Click **+ New** -> **Compute** -> **Azure Databricks**.
    *   Select your subscription and the Databricks workspace you created.
    *   Select "Existing Interactive Cluster" and choose the `OlympicCluster` you created.
    *   Click **Create**.
3.  **Create Pipeline**:
    *   Go to **Author** (pencil icon).
    *   Click **+** -> **Pipeline** -> **Import from pipeline template** (or just create new and copy JSON).
    *   *Easier method*: Click **...** next to Pipelines -> **New pipeline**.
    *   Click the **{}** (Code) button at the top right.
    *   Paste the content of `pipelines/pipeline_olympic_etl.json`.
    *   **Fix References**: You might need to re-select the "Linked Service" in each activity to match the one you created in step 2.
4.  **Trigger Run**:
    *   Click **Debug** or **Add trigger** -> **Trigger now**.
    *   Wait for it to finish. Green checks mean success.

---

## Phase 7: Synapse & Power BI

1.  **Setup Synapse Tables**:
    *   In Azure Portal, go to your Synapse Workspace.
    *   Open Synapse Studio.
    *   Go to **Develop** -> **+** -> **SQL script**.
    *   Paste the content of `sql/create_tables.sql`.
    *   Replace `<storage_account>` with your storage account name.
    *   Run the script.
2.  **Visualize in Power BI**:
    *   Open Power BI Desktop.
    *   **Get Data** -> **Azure Synapse Analytics**.
    *   Server: Go to Azure Portal -> Synapse Workspace -> Overview. Copy the "Serverless SQL endpoint".
    *   Database: `OlympicDB`.
    *   Select `DirectQuery`.
    *   Load the tables and build your charts!

---

## Phase 8: Cleanup (Very Important)

When you are done showing off the project:
1.  Open Terminal.
2.  `cd infrastructure`
3.  `terraform destroy`
4.  Type `yes`.
*This deletes everything so you don't get charged.*
