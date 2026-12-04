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
    # First we create a simple method that gives us a table of workers that work on ongoing projects

    # Then we go through each employee and for each employee if we cant find him on the "ongoing workers" it means he doesnt work now and he is not assigned
    cursor.execute("""
    WITH helper_tbl AS (
    SELECT employee.emp_id
    FROM project, assignment, employee
    WHERE project.project_id = assignment.project_id
    AND assignment.emp_id = employee.emp_id
    AND end_date IS NULL
)


    SELECT e.emp_id, e.first_name, e.last_name
    FROM employee AS e
    WHERE NOT EXISTS (
        SELECT *
        FROM helper_tbl
        WHERE helper_tbl.emp_id = e.emp_id
    )
    ORDER BY e.emp_id
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
