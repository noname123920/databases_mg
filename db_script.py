import psycopg2

conn = psycopg2.connect(
	dbname="study",
	user="misak2006mail.ru",
	host="localhost"
)

cur = conn.cursor()

cur.execute("SELECT * FROM wells ORDER BY id;")

rows = cur.fetchall()
for row in rows:
	print(f"ID: {row[0]}, Название: {row[1]}, Глубина: {row[2]}, Месторождение: {row[3]}")

cur.close()
conn.close()
