import json
from connection import get_connection

conn = None
cur = None

try:
    conn = get_connection('python')
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM roles;")
    rows= cur.fetchall()
    roles = [{"id": row[0], "name": row[1]} for row in rows]
    print(json.dumps(roles))
except Exception as e:
    print(json.dumps({"error": str(e)}))
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()