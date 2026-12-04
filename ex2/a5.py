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
        # (a) add two new employees
        """
        INSERT INTO employee (emp_id, first_name, last_name, email, hire_date, monthly_salary, dept_id, manager_id) VALUES
        (21, 'Noam', 'Biton', 'noam.biton@bar-ai.com', '2026-11-01', 17000, 1, 2),
        (22, 'Rotem', 'Hadad', 'rotem.hadad@bar-ai.com', '2026-11-01', 11000, 4, 5)
        """,

        # (b) add new model 'BarGPT-3 Reasoning Ultra'
        """
        INSERT INTO ai_model (model_id, model_name, model_type, release_date, price_per_1k_tokens, lead_engineer_id) VALUES
        (8, 'BarGPT-3 Reasoning Ultra', 'LLM', '2026-11-01', 0.0800, 2)
        """,

        # (c) add new customer 'Carmel Robotics'
        """
        INSERT INTO customer (customer_id, company_name, country, industry, joined_date, tier, account_manager_id) VALUES
        (11, 'Carmel Robotics', 'Israel', 'Robotics', '2026-11-01', 'Pro', 15)
        """,

        # (d) add new project 'Warehouse Robot Planner' (end_date is NULL)
        """
        INSERT INTO project (project_id, project_name, customer_id, dept_id, model_id, start_date, end_date, budget) VALUES
        (12, 'Warehouse Robot Planner', 11, 1, 8, '2026-11-01', NULL, 200000)
        """,

        # (e) add employee 21 on project 12 (hours_per_week gets the default value of 10)
        """
        INSERT INTO assignment (emp_id, project_id, role) VALUES
        (21, 12, 'Researcher')
        """,

        # (e) add employee 2 on project 12
        """
        INSERT INTO assignment (emp_id, project_id, role, hours_per_week) VALUES
        (2, 12, 'Tech Lead', 5)
        """,

        # (f) update usage of Carmel Robotics on model 8 (auto increment because usage_id is not given)
        """
        INSERT INTO api_usage (customer_id, model_id, usage_date, tokens) VALUES
        (11, 8, '2026-11-05', 40000)
        """,
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
