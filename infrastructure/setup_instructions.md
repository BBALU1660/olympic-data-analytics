# Azure Environment Setup Instructions

## Prerequisites
1.  **Azure CLI**: Install from [here](https://docs.microsoft.com/en-us/cli/azure/install-azure-cli).
2.  **Terraform**: Install from [here](https://www.terraform.io/downloads.html).
3.  **Azure Subscription**: You need an active subscription.

## Steps

### 1. Login to Azure
Open a terminal and run:
```bash
az login
```

### 2. Initialize Terraform
Navigate to the `infrastructure` directory:
```bash
cd infrastructure
terraform init
```

### 3. Plan Deployment
Review the resources that will be created:
```bash
terraform plan -out=tfplan
```
*Note: You will be prompted for a `sql_password`. Enter a strong password.*

### 4. Apply Deployment
Provision the resources:
```bash
terraform apply tfplan
```

### 5. Post-Deployment
After successful deployment, note the names of the created resources (ADF, Databricks, Synapse, Storage Account). You will need these for the next steps.
