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
    # First we create a simple method that returns a line for each department with its id, name and average salary for each department
    # Then we just join employee and dept_avg tables together and calculate the diff. (we already have the average from the WITH method)
    cursor.execute("""
    WITH dept_avg AS (
        SELECT department.dept_id, department.name AS dept_name, AVG(employee.monthly_salary) AS avg_salary
        FROM employee, department
        WHERE employee.dept_id = department.dept_id
        GROUP BY department.dept_id, department.name
    )

    SELECT emp_id, first_name, last_name, dept_name AS department, monthly_salary, avg_salary AS dept_avg_salary , monthly_salary - avg_salary AS diff_from_avg

    FROM employee, dept_avg

    WHERE employee.dept_id = dept_avg.dept_id

    ORDER BY department, monthly_salary DESC , emp_id
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
