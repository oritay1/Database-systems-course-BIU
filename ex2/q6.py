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
    # First we join api usage and customer tables together and filter accordingly. then we use the window fucntion lag: we partition by company_name and order the dates, then we use LAG to compute the diff.
    cursor.execute("""
    SELECT customer.company_name, api_usage.usage_date, api_usage.tokens,
    tokens - LAG(tokens, 1) OVER (PARTITION BY customer.company_name ORDER BY usage_date) AS tokens_change
    FROM api_usage,customer
    WHERE api_usage.customer_id = customer.customer_id
    ORDER BY customer.company_name, usage_date
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
