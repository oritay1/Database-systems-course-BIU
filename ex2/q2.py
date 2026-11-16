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
    # 2 of the collums we return are easy - model name and model type from ai_models table
    # the 2 other columns are tricky:
        # num_records column: we use left join of ai_model and api_usage tables and filter by model_id. we use left join because there could be an model that was not used and we dont want to lose it. then we group by ai_model.model_id, model_name, model_type. then we use the CASE we learnt to differ from models that were used or not (we dont have to) then we count how many were used.
        # total_tokens column: here we do the same but we use the CASE to again differ from used and not used. if the model was used we SUM the tokens else we give total tokens 0. 
    cursor.execute("""
        SELECT model_name, model_type,
        CASE
            WHEN api_usage.model_id IS NULL THEN 0
            ELSE  COUNT(api_usage.model_id)
        END AS num_records,

        CASE
            WHEN api_usage.model_id IS NULL THEN 0
            ELSE  SUM(tokens)
        END AS total_tokens

        FROM ai_model
        LEFT JOIN api_usage ON ai_model.model_id = api_usage.model_id
        GROUP BY ai_model.model_id, model_name, model_type

        ORDER BY total_tokens DESC, model_name
    """)
    print(', '.join(str(row) for row in cursor.fetchall()))
    cursor.close()
    mydb.close()
