from connection import get_connection

conn = None
cur = None

try:
    conn = get_connection()
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute("DROP DATABASE IF EXISTS python WITH (FORCE);")
    print("Success")
except Exception as e:
    print ("Failed:", e)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()

