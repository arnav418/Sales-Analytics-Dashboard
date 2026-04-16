import pymysql

conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="arnav123",
    database="sales_db",
    port=3306
)

print("Connected Successfully!")

conn.close()