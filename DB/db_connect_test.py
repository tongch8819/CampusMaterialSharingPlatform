import pymysql

conn = pymysql.connect(
    host='localhost',
    user='tong',
    password='123456',
    database='campus_resource_db',
    port=3306,
    charset='utf8mb4'
)
print("连接成功！")
conn.close()