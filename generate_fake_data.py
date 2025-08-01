import pandas as pd
import numpy as np
from faker import Faker
import random
import os


fake = Faker()

def generate_data(rows=1000):
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Toys']
    data = []
    for _ in range(rows):
        data.append({
            "Date": fake.date_between(start_date="-1y", end_date="today"),
            "Customer": fake.name(),
            "Product": fake.word(),
            "Category": random.choice(categories),
            "Region": random.choice(["North", "South", "East", "West"]),
            "Units Sold": random.randint(1, 10),
            "Unit Price": round(random.uniform(10.0, 100.0), 2),
        })
    df = pd.DataFrame(data)
    df["Total Revenue"] = df["Units Sold"] * df["Unit Price"]
    df.to_excel("C:/Users/Seb/Desktop/New folder/sales_data.xlsx", index= False)
    print(" Data generated and saved to 'data/sales_data.xlsx'")

if __name__ == "__main__":
    generate_data()
