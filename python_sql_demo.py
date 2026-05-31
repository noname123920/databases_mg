import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

conn = psycopg2.connect(
    dbname = "demo",
    host = "localhost",
    port =  "5432"
)

cur = conn.cursor()

cur.execute("SELECT status, COUNT(*) FROM flights GROUP BY status;")

rows = cur.fetchall()
for row in rows:
    print(f"Статус: {row[0]}, Рейсов: {row[1]}")

df = pd.DataFrame(rows, columns=["status", "count"])

plt.bar(df["status"], df["count"], color="blue")
plt.xlabel("Статус")
plt.ylabel("Количество")
plt.show()

cur.close()
conn.close()