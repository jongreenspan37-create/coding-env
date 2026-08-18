import os
import psycopg2

conn_params = {
    "host": os.environ["POSTGRES_HOST"],
    "port": 5432,
    "dbname": os.environ["POSTGRES_DB"],
    "user": os.environ["POSTGRES_USER"],
    "password": os.environ["POSTGRES_PASSWORD"],
}

try:
    conn = psycopg2.connect(**conn_params)
    cur = conn.cursor()
    cur.execute("SELECT version();)")
    result = cur.fetchone()
    print ("Connection success:" , result)
except:
    print ("connection failed:", e)
finally:
    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()



