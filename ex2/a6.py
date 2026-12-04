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
        # (a) 8% raise for all employees of the 'Research' department
        # the subquery finds the dept_id of 'Research' (it returns a single value which is why i can use '=' operator here)
        """
        UPDATE employee
        SET monthly_salary = monthly_salary * 1.08
        WHERE dept_id = (SELECT dept_id
                         FROM department
                         WHERE name = 'Research')
        """,

        # (b) update customer tier who total tokens >= 1,000,000 to 'Enterprise' tier
        """
        UPDATE customer
        SET tier = 'Enterprise'
        WHERE customer_id IN (SELECT customer_id
                              FROM api_usage
                              GROUP BY customer_id
                              HAVING SUM(tokens) >= 1000000)
        """,

        # (c) update customer tier who total tokens less than 1,000,000 and at least 200000 to 'Pro' tier
        """
        UPDATE customer
        SET tier = 'Pro'
        WHERE customer_id IN (SELECT customer_id
                              FROM api_usage
                              GROUP BY customer_id
                              HAVING SUM(tokens) < 1000000
                              AND SUM(tokens) >= 200000)
        """,

        # (d) Israeli customers without an account manager gets employee 15
        """
        UPDATE customer
        SET account_manager_id = 15
        WHERE account_manager_id IS NULL AND country = 'Israel'
        """,

        # (d) all customers from outside Israel gets employee 16
        """
        UPDATE customer
        SET account_manager_id = 16
        WHERE country != 'Israel'
        """,

        # (e) update the end date of the project:'X-Ray Triage' to 2026-10-31
        """
        UPDATE project
        SET end_date = '2026-10-31'
        WHERE project_name = 'X-Ray Triage'
        """,

        # (f) 'BarVision-Lite' released on 2026-11-10, lead engineer -> employee 19
        """
        UPDATE ai_model
        SET release_date = '2026-11-10' ,lead_engineer_id = 19
        WHERE model_name = 'BarVision-Lite'
        """,
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
