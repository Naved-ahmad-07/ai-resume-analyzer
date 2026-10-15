from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT * FROM analysis_history")
records = cursor.fetchall()

for record in records:
    print(record)

conn.close()