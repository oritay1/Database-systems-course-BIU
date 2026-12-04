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
    # First we create a simple method that gives us a table with the department name and its total budget.
    # then we run a query that runs a sub query.
    # the sub query searches for the max budget. and the query searches a department that has this max budget.
    cursor.execute("""
    WITH helper_tbl AS(
    SELECT name AS department, SUM(project.budget) AS total_budget
    FROM project, department
    WHERE project.dept_id = department.dept_id
    GROUP BY project.dept_id, name
    ORDER BY name
    )

    SELECT department , total_budget
    FROM helper_tbl
    WHERE total_budget = (
        SELECT MAX(total_budget)
        FROM helper_tbl
    )
    ORDER BY department
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
