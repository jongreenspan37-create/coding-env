from connection import get_connection

conn = None
cur = None

try:
    conn = get_connection('python')
    cur = conn.cursor()

    sql_roles = ("CREATE TABLE roles ("
                 "id int PRIMARY KEY,"
                 "name varchar(255)"
                 ");")
    sql_users = ("CREATE TABLE users ( "
            "id SERIAL PRIMARY KEY,"
            "LastName varchar(255),"
            "FirstName varchar(255),"
            "email varchar(255),"
            "role_id int CONSTRAINT fk_role REFERENCES roles(id)"
            ");")
    cur.execute(sql_roles)
    cur.execute(sql_users)
    conn.commit()
    print("User and Role tables have been created")                

except Exception as e:
    print ("connection failed:", e)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()