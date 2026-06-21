from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Uber Data Warehouse") \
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

# print("Users")
# users_df.show()

# print("Drivers")
# drivers_df.show()

# print("Trips")
# trips_df.show()

# print("Payments")
# payments_df.show()

trip_analytics = trips_df \
    .join(users_df, "user_id") \
    .join(drivers_df, "driver_id")

trip_analytics.show()

trip_analytics.groupBy("driver_name") \
    .sum("fare") \
    .show()

trip_analytics.write \
    .mode("overwrite") \
    .csv(
        "data/processed/trip_analytics",
        header=True
    )
spark.stop()