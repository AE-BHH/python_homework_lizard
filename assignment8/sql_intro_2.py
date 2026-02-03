import pandas as pd
import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    query = """SELECT li.line_item_id, li.quantity, li.product_id, p.product_name, p.price FROM line_items li JOIN products p ON li.product_id = p.product_id """

    df = pd.read_sql_query(query, conn)
    print(df.head(5))

    df["total"] = df["quantity"] * df["price"]
    print(df.head(5))

    df_grouped = df.groupby("product_id").agg(
        {"line_item_id": "count", "total": "sum", "product_name": "first"}
    )
    print(df_grouped.head(5))

    df_sorted = df_grouped.sort_values(by="product_name")
    print(df_sorted)

    df_sorted.to_csv("./order_summary.csv")
    conn.close()
