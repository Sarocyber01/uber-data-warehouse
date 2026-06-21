CREATE TABLE dim_users(
    user_id INT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100)
);

CREATE TABLE dim_drivers(
    driver_id INT PRIMARY KEY,
    name VARCHAR(100),
    rating DECIMAL(3,2)
);

CREATE TABLE fact_trips(
    trip_id INT PRIMARY KEY,
    user_id INT,
    driver_id INT,
    distance_km DECIMAL(10,2),
    fare DECIMAL(10,2)
);