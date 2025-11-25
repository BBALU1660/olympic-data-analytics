# DBTITLE 1,Ingest Bronze Layer
from pyspark.sql.functions import current_timestamp, input_file_name

# Set Storage Account Key
spark.conf.set(
    "fs.azure.account.key.adlsolympicnikhil001.dfs.core.windows.net",
    "<YOUR_ACCESS_KEY>"
)

# Define paths
raw_path = "abfss://bronze@adlsolympicnikhil001.dfs.core.windows.net/"
bronze_path = "abfss://bronze@adlsolympicnikhil001.dfs.core.windows.net/delta"

# Read CSVs
df_athletes = spark.read.format("csv").option("header", "true").option("inferSchema", "true").load(f"{raw_path}/athlete_events.csv")
df_regions = spark.read.format("csv").option("header", "true").option("inferSchema", "true").load(f"{raw_path}/noc_regions.csv")

# Add metadata
df_athletes = df_athletes.withColumn("ingestion_time", current_timestamp()).withColumn("source_file", input_file_name())
df_regions = df_regions.withColumn("ingestion_time", current_timestamp()).withColumn("source_file", input_file_name())

# Write to Delta
df_athletes.write.format("delta").mode("overwrite").save(f"{bronze_path}/athlete_events")
df_regions.write.format("delta").mode("overwrite").save(f"{bronze_path}/noc_regions")

print("Bronze layer ingestion complete.")
