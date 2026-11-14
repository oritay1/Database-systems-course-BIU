import mysql.connector
if __name__ == '__main__':
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        port="3307",
    )
    cursor = mydb.cursor()
    statements = [
        # (a) creating the 'bar_ai' database with CREATE DATABASE command.
        """
        CREATE DATABASE bar_ai
        """
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
