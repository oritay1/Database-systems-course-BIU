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
        # (a) create office table
        """
        CREATE TABLE office (
        office_id INT PRIMARY KEY,
        city VARCHAR(50) NOT NULL,
        country VARCHAR(50) NOT NULL DEFAULT 'Israel',
        capacity INT NOT NULL CHECK (capacity > 0)
        )
        """,

        # (a) insert into office table
        """
        INSERT INTO office (office_id, city, country, capacity) VALUES
        (1, 'Ramat Gan', 'Israel', 250),
        (2, 'Tel Aviv', 'Israel', 120),
        (3, 'Haifa', 'Israel', 80),
        (4, 'Berlin', 'Germany', 40)
        """,

        # (b)(i) add office_id to department, right after name
        """
        ALTER TABLE department ADD COLUMN office_id INT NOT NULL AFTER name
        """,

        # (b)(ii) fill office_id (according to he department’s location is the office’s city)
        """
        UPDATE department SET office_id = 1 WHERE location = 'Ramat Gan'
        """,

        # (b)(ii)
        """
        UPDATE department SET office_id = 2 WHERE location = 'Tel Aviv'
        """,

        # (b)(ii)
        """
        UPDATE department SET office_id = 3 WHERE location = 'Haifa'
        """,

        # (b)(ii)
        """
        UPDATE department SET office_id = 4 WHERE location = 'Berlin'
        """,

        # (b)(iii) add foreign key: department(office_id) -> office(office_id)
        """
        ALTER TABLE department ADD FOREIGN KEY (office_id) REFERENCES office(office_id)
        """,

        # (b)(iv) delete the location column in department table
        """
        ALTER TABLE department DROP COLUMN location
        """,

        # (c)(i) add 'tier' column to customer table (add as last column)
        """
        ALTER TABLE customer ADD COLUMN tier VARCHAR(10) NOT NULL DEFAULT 'Basic' AFTER joined_date
        """,
        # Answer: The tier of the 10 existing customers is: 'Basic' because we defined the collumn as NOT NULL and with a default value. Because we haven't given it any value and it cant be null it gets the default value which is 'Basic' tier.

        # (c)(ii) add check on tier collumn in customer table
        """
        ALTER TABLE customer ADD CHECK (tier IN ('Basic', 'Pro', 'Enterprise'))
        """,

        # (c)(iii) add 'account_manager_id' column to customer table (add as last column) + foreign key from it to employee(emp_id)
        """
        ALTER TABLE customer ADD COLUMN account_manager_id INT AFTER tier
        """,

        # (c)(iii)
        """
        ALTER TABLE customer ADD FOREIGN KEY (account_manager_id) REFERENCES employee(emp_id) ON DELETE SET NULL
        """,

        # (d) change ai_model.model_name column to type: VARCHAR(60)
        """
        ALTER TABLE ai_model MODIFY COLUMN model_name VARCHAR(60) NOT NULL
        """,
        # Answer: before this change the column ai_model.model_name was defined as: VARCHAR(20). The name 'BarGPT-3 Reasoning Ultra' is more than 20 letters,thus trying to insert this model before this change would cause it to give an error and skip the insert command (rejects the command) and wouln't insert the model to the table.

        # (e) rename the column: employee.salary to monthly_salary
        """
        ALTER TABLE employee RENAME COLUMN salary TO monthly_salary
        """,

        # (e) add check monthly_salary > 0
        """
        ALTER TABLE employee ADD CHECK (monthly_salary > 0)
        """,

        # (f) create api_usage table
        """
        CREATE TABLE api_usage (
        usage_id INT UNIQUE AUTO_INCREMENT,
        customer_id INT NOT NULL,
        model_id INT NOT NULL,
        usage_date DATE NOT NULL,
        tokens INT NOT NULL CHECK (tokens > 0),
        PRIMARY KEY (customer_id, model_id, usage_date),
        FOREIGN KEY (customer_id) REFERENCES customer(customer_id) ON DELETE CASCADE,
        FOREIGN KEY (model_id) REFERENCES ai_model(model_id) ON DELETE RESTRICT
        )
        """,

        # (f) insert the usage rows
        """
        INSERT INTO api_usage (customer_id, model_id, usage_date, tokens) VALUES
        (1, 2, '2026-07-01', 120000),
        (1, 3, '2026-07-15', 80000),
        (1, 2, '2026-08-01', 150000),
        (1, 3, '2026-09-01', 95000),
        (1, 2, '2026-10-01', 90000),
        (2, 1, '2026-07-03', 40000),
        (2, 4, '2026-08-03', 60000),
        (2, 4, '2026-09-03', 75000),
        (2, 1, '2026-10-03', 30000),
        (3, 2, '2026-07-05', 300000),
        (3, 4, '2026-07-20', 110000),
        (3, 2, '2026-08-05', 280000),
        (3, 6, '2026-09-05', 200000),
        (3, 2, '2026-10-05', 320000),
        (4, 3, '2026-07-10', 50000),
        (4, 3, '2026-08-10', 65000),
        (4, 5, '2026-09-10', 500000),
        (5, 3, '2026-08-12', 20000),
        (6, 6, '2026-09-15', 150000),
        (6, 6, '2026-10-15', 180000),
        (7, 5, '2026-07-20', 900000),
        (7, 5, '2026-08-20', 1100000),
        (7, 1, '2026-09-20', 10000),
        (8, 6, '2026-10-01', 60000),
        (8, 4, '2026-10-20', 25000),
        (9, 1, '2026-10-25', 5000)
        """,
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
