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
    # First we create a simple method that uses a window function: DENSE RANK so we can rank the salaries by department (we cant do it in WHERE in one query)
    # Then we just join employee , department and the new table and we filter by the people that got rank 1 or 2.
    cursor.execute("""
    WITH rank_tbl AS (
    SELECT emp_id, DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.monthly_salary DESC) AS salary_rank
    FROM employee AS e
    )


    SELECT department.name AS department, employee.emp_id,employee.first_name,employee.last_name, employee.monthly_salary, rank_tbl.salary_rank 

    FROM employee, department, rank_tbl
    WHERE employee.emp_id = rank_tbl.emp_id
    AND employee.dept_id = department.dept_id
    AND rank_tbl.salary_rank <= 2
    ORDER BY department, salary_rank,employee.emp_id
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
