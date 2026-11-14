import mysql.connector
if __name__ == '__main__':
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="bar_ai",
        port="3307",
    )
    cursor = mydb.cursor()
    statements = [
        # (a) create the view ongoing_projects
        """
        CREATE VIEW ongoing_projects AS
        SELECT p.project_id, p.project_name, c.company_name, d.name AS department
        FROM project p, customer c, department d
        WHERE p.customer_id = c.customer_id
        AND p.dept_id = d.dept_id
        AND p.end_date IS NULL
        """,

        # (b) select all the rows of the view
        """
        SELECT *
        FROM ongoing_projects
        """,
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
