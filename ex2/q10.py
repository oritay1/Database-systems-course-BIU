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
    # First we create a simple method that gives us a table that connects each usage line to the model and calculates the cost per usage according to the formula.
    # Then we create a simple method that gives us a table which connects each customer with its total cost (in all usages)
    # Then we go through each customer and for each customer we take the one that its total cost is bigger that the average (average calculated in sub query). we also conncet customer table to the helper_2_tbl to extract tier and company name.
    cursor.execute("""
    WITH helper_tbl AS (
    SELECT customer_id, tokens, (tokens / 1000) * price_per_1k_tokens AS cost_per_usage
    FROM api_usage, ai_model
    WHERE api_usage.model_id = ai_model.model_id
    ),

    helper_2_tbl AS (
        SELECT customer_id, SUM(cost_per_usage) AS total_cost
        FROM helper_tbl
        GROUP BY customer_id
    )
    SELECT company_name , tier, total_cost
    FROM helper_2_tbl, customer
    WHERE total_cost > (
        SELECT AVG(total_cost)
        FROM helper_2_tbl
        )
    AND helper_2_tbl.customer_id = customer.customer_id
    ORDER BY total_cost DESC
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
