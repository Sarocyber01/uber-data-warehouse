from sqlalchemy import create_engine
import pandas as pd

engine = create_engine(
    "postgresql://localhost/uber_dw"
)

users = pd.read_csv("data/raw/users.csv")
drivers = pd.read_csv("data/raw/drivers.csv")
trips = pd.read_csv("data/raw/trips.csv")

drivers = pd.read_csv("data/raw/drivers.csv")

drivers.rename(
    columns={"driver_name": "name"},
    inplace=True
)

users.to_sql(
    "dim_users",
    engine,
    if_exists="replace",
    index=False
)

drivers.to_sql(
    "dim_drivers",
    engine,
    if_exists="replace",
    index=False
)

trips.to_sql(
    "fact_trips",
    engine,
    if_exists="replace",
    index=False
)

print("Data Loaded Successfully")