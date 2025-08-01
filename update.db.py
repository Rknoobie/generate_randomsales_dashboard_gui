import pandas as pd
import sqlite3

def load_data_to_db(excel_path, db_path):
    df = pd.read_excel(excel_path)
    conn = sqlite3.connect(db_path)
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()
    print(" Databse updated with Excel Data.")

if __name__ == "__main__":
    load_data_to_db(
        "C:/Users/Seb/Desktop/New folder/sales_data.xlsx", 
        "C:/Users/Seb/Desktop/New folder/sales_data.db"
    )