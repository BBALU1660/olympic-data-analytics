# DBTITLE 1,Transform Silver Layer
from pyspark.sql.functions import col, split, when

# Set Storage Account Key
spark.conf.set(
    "fs.azure.account.key.adlsolympicnikhil001.dfs.core.windows.net",
    "<YOUR_ACCESS_KEY>"
)

# Define paths
bronze_path = "abfss://bronze@adlsolympicnikhil001.dfs.core.windows.net/delta"
silver_path = "abfss://silver@adlsolympicnikhil001.dfs.core.windows.net/delta"

# Read Bronze
df_athletes = spark.read.format("delta").load(f"{bronze_path}/athlete_events")
df_regions = spark.read.format("delta").load(f"{bronze_path}/noc_regions")

# Transformations
# 1. Split Games into Year and Season
df_athletes = df_athletes.withColumn("Year", split(col("Games"), " ")[0].cast("int")) \
                         .withColumn("Season", split(col("Games"), " ")[1])

# 2. Handle missing values (example)
df_athletes = df_athletes.fillna({"Medal": "NA", "Age": 0, "Height": 0, "Weight": 0})

# 3. Join with Regions
# Drop metadata columns from regions to avoid duplicates
df_regions_clean = df_regions.drop("ingestion_time", "source_file")
df_joined = df_athletes.join(df_regions_clean, df_athletes.NOC == df_regions_clean.NOC, "left").drop(df_regions_clean.NOC)

# Write to Silver
df_joined.write.format("delta").mode("overwrite").save(f"{silver_path}/olympic_data_clean")

print("Silver layer transformation complete.")
