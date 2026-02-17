import mysql.connector
from config import DB_CONFIG

def load_data(df):

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO sales
            (order_id, customer_id, order_date, product, category, quantity, price, total_amount)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()

    print("Data Loaded Successfully")
