from connection import get_connection
import psycopg2


conn = None
cur = None

try:
    conn = get_connection()
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute("CREATE DATABASE python;")
    print("A database called python has been created")
except psycopg2.errors.DuplicateDatabase:
    print("Database already exists")
except Exception as e:
    print ("connection failed:", e)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()



