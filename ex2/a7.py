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
        # (a) Update: the 'Data' department
        """
        UPDATE department
        SET dept_id = 50
        WHERE name = 'Data'
        """,
        # Explanation: in department table, the dept_id of 'Data' department changed from 5 to 50.
        #              in employees table the dept_id of 'Data' department changed from 5 to 50.
        #              in project table the dept_id of 'Data' department changed from 5 to 50.
        # It happend because we defined the forgien key as ON UPDATE CASCADE in employees and project tables
        

        # (b) Delete: the customer 'Lisbon Media'
        """
        DELETE FROM customer
        WHERE company_name = 'Lisbon Media'
        """,
        # Explanation: in customer table, the line containing the customer 'Lisbon Media' was deleted
        #              in project table the lines containing the forgien key to the customer id of 'Lisbon Media' was deleted
        #              in assignment table the lines containing the forgien key to the project id of the project of 'Lisbon Media' was deleted
        #              in api_usage table the lines containing the forgien key to the customer id of 'Lisbon Media' was deleted
        # It happend because we defined the forgien keys as ON DELETE CASCADE in project, assignment and api_usage tables

        # (c) Update: employee 18 becomes the lead engineer of 'BarEmbed' instead of employee 17
        """
        UPDATE ai_model
        SET lead_engineer_id = 18
        WHERE model_name = 'BarEmbed'
        """,
        # Explanation: in ai_model table the lead_engineer_id in line with model BarEmbed has changed from 17 to 18

        # (c) Delete: employee 17
        """
        DELETE FROM employee
        WHERE emp_id = 17
        """,
        # Explanation: in ai_model table nothing has changed
        #              in employee table employee 17 has been removed and manager_id of employee 18 is NULL (because employee 17 was his manager)
        #              in assignment table all the lines with projects of employee 17 have been removed
        # it happend because on employee table the forgien key of manager_id is defined as ON DELETE SET NULL
        # and the forgien key employee(emp_id) is define as ON DELETE SET NULL.
        # In assignment the forgien key employee(emp_id) is define as ON DELETE CASCADE

        # (d) Delete: the Haifa office
        # """
        # DELETE FROM office
        # WHERE city='Haifa'
        # """,
        # Explanation: We got and error because we didnt define a deletion policy for the forgien key in department table. the default policy is restrict.
        # If we would set ON DELETE SET NULL on department.office_id it still wont work here because the column is defined as NOT NULL

        # (e) Delete: usage records from before 2026-07-10
        """
        DELETE FROM api_usage
        WHERE usage_date<'2026-07-10'
        """,
        # Explanation: 3 lines were deleted from api_usage tables and no other tables were changed. This is because CASCADE deletion policy only works on deletions from father.
        #              the api_usage is a child and not a father. when you delete a line from a child, the father isnt affected.

        # (f) Delete: the 'Research' department
        # """
        # DELETE FROM department
        # WHERE name='Research'
        # """,
        # Explanation: We got an error because we in project table we defined ON DELETE RESTRICT. that means it wont let us delete when we try to delete in the father table.
        # in the employee table the deletion method is defined as SET NULL but it doesnt matter because it conflicts with RESTRICT and the command fails.

        # (g) Delete: the model 'BarGPT-1'
        # """
        # DELETE FROM ai_model
        # WHERE model_name='BarGPT-1'
        # """,
        # Explanation: We got an error. nothing happend to project 3. That is because model_id in usage table is defined with ON DELETE RESTRICT so deletion is blocked and the entire command is blocked

        # (h) Update: customer_id of 'Yam Bank' from 3 to 30
        # """
        # UPDATE customer
        # SET customer_id = 30
        # WHERE company_name = 'Yam Bank'
        # """,
        # Explanation: We got an error and nothing has changed. that is because there is no policy of ON UPDATE on this forgien key.
        # in (a) we did have an update policy so updating was successful.

        # (i) Insert: assign employee 99 to project 1 as a 'Researcher'
        # """
        # INSERT INTO assignment (emp_id, project_id, role)
        # VALUES (99, 1, 'Researcher')
        # """,
        # Explanation: We got an error and nothing has changed. That is because There is no employee with emp_id 99.
    ]
    for statement in statements:
        cursor.execute(statement)
        if cursor.with_rows:
            print(cursor.fetchall())
    mydb.commit()
    cursor.close()
    mydb.close()
