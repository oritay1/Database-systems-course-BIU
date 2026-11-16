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
    # 2 of the collums we return are easy - we just take the employee first and last name as use concat.
    # the 2 other columns are tricky:
        # department column: we use left join of employee and department tables and filter by dept_id. we use left join because there could be an employee without any department and we dont want to lose him. they we use the CASE we learnt to differ from emplyees with or without department
        # manager_name column: we use left join of the table with employee table and filter by e1.manager_id and e2.emp_id. that is because for employee X there is manager Y and manager Y is an employee in table e2. we use left join because there could be an employee without any manager and we dont want to lose him. then we use the CASE we learnt to differ from emplyees with or without manager
    cursor.execute("""
        SELECT e1.emp_id, CONCAT(e1.first_name, ' ', e1.last_name) AS employee_name,
        CASE
            WHEN department.name IS NULL THEN 'No Department'
            ELSE department.name
        END AS department,

        CASE
            WHEN e2.emp_id IS NULL THEN 'No Manager'
            ELSE CONCAT(e2.first_name, ' ', e2.last_name)
        END AS manager_name

        FROM employee AS e1
        LEFT JOIN department ON e1.dept_id = department.dept_id
        LEFT JOIN employee AS e2 ON e1.manager_id = e2.emp_id
        ORDER BY e1.emp_id
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
