import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="uber_dw",
    user="iglsaro"
)

cur = conn.cursor()

cur.execute("""
SELECT COUNT(*)
FROM fact_trips
""")

count = cur.fetchone()[0]

if count == 0:
    raise Exception("No data found!")

print(f"SUCCESS: {count} records found")

cur.close()
conn.close()