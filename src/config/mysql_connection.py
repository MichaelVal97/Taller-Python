import pymysql.cursors

def get_mysql_connection():

    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='mercancia',
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection