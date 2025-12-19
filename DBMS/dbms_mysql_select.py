import pymysql

# Mysql 서버에 연결
conn = pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    passwd = "1234",
    database= "exampledb",
    charset="utf8mb4",
    # cursorclass=pymysql.cursors.DictCursor,
    # autocommit=True
)

# 커서 생성 -> 명령어 작성
cursor = conn.cursor()

# 명령어 실행
# cursor.execute("select database()")
# cursor.execute("use exampledb;")
cursor.execute("select * from employees;")
employees = cursor.fetchall()
print(employees)
# sql = "select * from employees;"
# cursor.execute(sql)
# employees = cursor.fetchall();
# for employee in employees:
#     print(employee)
conn.close()