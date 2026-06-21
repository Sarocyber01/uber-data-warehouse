from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import rank, col

spark = SparkSession.builder \
    .appName("Uber Data Warehouse") \
    .config(
        "spark.jars",
        "jdbc/postgresql-42.7.11.jar"
    ) \
    .getOrCreate()

users_df = spark.read.csv(
    "data/raw/users.csv",
    header=True,
    inferSchema=True
)

drivers_df = spark.read.csv(
    "data/raw/drivers.csv",
    header=True,
    inferSchema=True
)

trips_df = spark.read.csv(
    "data/raw/trips.csv",
    header=True,
    inferSchema=True
)

payments_df = spark.read.csv(
    "data/raw/payments.csv",
    header=True,
    inferSchema=True
)

users_df = users_df.dropDuplicates()

drivers_df = drivers_df.dropDuplicates()

trips_df = trips_df.dropDuplicates()

payments_df = payments_df.dropDuplicates()

# users_df.show()
# drivers_df.show()
# trips_df.show()
# payments_df.show()

trip_analytics = trips_df \
    .join(users_df, "user_id") \
    .join(drivers_df, "driver_id") \
    .join(payments_df, "trip_id")

# trip_analytics.show(truncate=False)

final_df = trip_analytics.select(
    "trip_id",
    "user_id",
    "driver_id",
    users_df["name"].alias("user_name"),
    "city",
    drivers_df["name"].alias("driver_name"),
    "rating",
    "distance_km",
    "fare",
    "payment_mode"
)

trip_analytics.groupBy() \
    .sum("fare") \
    .show()

trip_analytics.groupBy("driver_id") \
    .sum("fare") \
    .show()

trip_analytics.groupBy("city") \
    .sum("fare") \
    .show()
window_spec = Window.orderBy(
    col("fare").desc()
)

ranked_df = trip_analytics.withColumn(
    "trip_rank",
    rank().over(window_spec)
)

ranked_df.show()
trip_analytics.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("data/processed/trip_analytics")

final_df.write \
    .format("jdbc") \
    .option(
        "url",
        "jdbc:postgresql://localhost:5432/uber_dw"
    ) \
    .option(
        "dbtable",
        "trip_analytics"
    ) \
    .option(
        "user",
        "iglsaro"
    ) \
    .option(
        "driver",
        "org.postgresql.Driver"
    ) \
    .mode("overwrite") \
    .save()