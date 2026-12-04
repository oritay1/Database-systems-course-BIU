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
    # First we create a simple method that gives us a table that connects each usage line to the model and its type that used it.

    # Then we go through each customer and for each customer if we can find that 1 exists that used an LLN (first sub query) AND if we cant find one that used Vision (second sub query) then we return this customer.
    cursor.execute("""
    WITH helper_tbl AS (
    SELECT ai_model.model_name, model_type, usage_id, customer_id
    FROM ai_model,api_usage
    WHERE ai_model.model_id = api_usage.model_id
    )

    SELECT customer.customer_id, customer.company_name
    FROM customer
    WHERE EXISTS (
        SELECT *
        FROM helper_tbl
        WHERE customer.customer_id = helper_tbl.customer_id
        AND helper_tbl.model_type = 'LLM'
    )
    AND NOT EXISTS (
        SELECT *
        FROM helper_tbl
        WHERE customer.customer_id = helper_tbl.customer_id
        AND helper_tbl.model_type = 'Vision'
    )
    ORDER BY customer.customer_id
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
