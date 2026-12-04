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
    # First we use CASE to create another column that classifies the salary to 3 categories (salary cant be null so the classification covers all cases)
    # Then we group by the classification and we count how many employees in each group and average their salary
    # Then order of course
    cursor.execute("""
    SELECT
    CASE
        WHEN monthly_salary < 15000 THEN 'Junior'
        WHEN monthly_salary >= 15000 AND monthly_salary <= 25000 THEN 'Mid'
        ELSE 'Senior'
    END AS salary_level,
    COUNT(emp_id) AS num_employees, 
    AVG(monthly_salary) AS avg_salary

    FROM employee

    GROUP BY salary_level

    ORDER BY avg_salary DESC
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
