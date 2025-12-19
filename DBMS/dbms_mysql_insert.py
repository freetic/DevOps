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
sql1 = """
insert into employees(id, name, deptid, managerid)
values(200, "king", 2, 101);
"""
cursor.execute(sql1)
conn.commit()
print("데이터 삽입 완료")


conn.close()