from database.DB_connect import DBConnect
from model.gene import Gene


conn = DBConnect.get_connection()
cursor = conn.cursor(dictionary=True)
query = """
        SELECT *
        FROM gene
        """
cursor.execute(query)

result = []
for g in cursor:
    print(g)
    result.append(g)

cursor.close()
conn.close()
