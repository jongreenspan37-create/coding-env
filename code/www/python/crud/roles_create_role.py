import sys, json
from connection import get_connection

conn = None
cur = None

try:
    data = json.loads(sys.stdin.read())
    role_id = data['id']
    role_name = data['name']

    conn = get_connection('python')
    cur = conn.cursor()
    sql = "INSERT INTO roles (id, name) VALUES (%s, %s);"
    cur.execute(sql, (role_id, role_name))
    conn.commit()
    print("Role has been added to the table")
except Exception as e:
    print("Failed:", e)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()