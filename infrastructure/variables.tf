variable "resource_group_name" {
  default = "rg-olympic-analytics"
}

variable "location" {
  default = "Central India"
}

variable "storage_account_name" {
  default = "adlsolympicnikhil001" # Must be globally unique
}

variable "adf_name" {
  default = "adf-olympic-nikhil-001"
}

variable "databricks_name" {
  default = "dbw-olympic-nikhil-001"
}

variable "synapse_name" {
  default = "syn-olympic-nikhil-001"
}

variable "sql_password" {
  sensitive = true
}
