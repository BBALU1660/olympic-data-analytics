# DBTITLE 1,Aggregate Gold Layer
from pyspark.sql.functions import count, col, when

# Set Storage Account Key
spark.conf.set(
    "fs.azure.account.key.adlsolympicnikhil001.dfs.core.windows.net",
    "<YOUR_ACCESS_KEY>"
)

# Define paths
silver_path = "abfss://silver@adlsolympicnikhil001.dfs.core.windows.net/delta"
gold_path = "abfss://gold@adlsolympicnikhil001.dfs.core.windows.net/delta"

# Read Silver
df = spark.read.format("delta").load(f"{silver_path}/olympic_data_clean")

# Filter out bad data (NULL Year or Country)
df = df.dropna(subset=["Year", "region", "Sport"])

# Aggregations

# 1. Medal Tally by Country and Year
df_medals = df.filter(col("Medal") != "NA") \
              .groupBy("region", "Year", "Season", "Sport", "Medal") \
              .count() \
              .withColumnRenamed("count", "MedalCount") \
              .withColumnRenamed("region", "Country")

# 2. Athlete Stats
df_athlete_stats = df.groupBy("Name", "Sex", "region") \
                     .agg(count("Event").alias("TotalEvents"), \
                          count(when(col("Medal") != "NA", 1)).alias("TotalMedals")) \
                     .withColumnRenamed("region", "Country")

# 3. Gender Stats over time
from pyspark.sql.functions import countDistinct
df_gender = df.groupBy("Year", "Season", "Sex") \
              .agg(countDistinct("Name").alias("UniqueAthletes"))

# Write to Gold
df_medals.write.format("delta").mode("overwrite").option("mergeSchema", "true").save(f"{gold_path}/medal_tally")
df_athlete_stats.write.format("delta").mode("overwrite").option("mergeSchema", "true").save(f"{gold_path}/athlete_stats")
df_gender.write.format("delta").mode("overwrite").option("mergeSchema", "true").save(f"{gold_path}/gender_stats")

print("Gold layer aggregation complete.")
