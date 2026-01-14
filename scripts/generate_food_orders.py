import csv
import random
from datetime import datetime, timedelta

NUM_ORDERS = 5000
CITIES = ["Pune", "Mumbai", "Bangalore", "Delhi", "Hyderabad"]
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 12, 31)

def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

with open("../data/raw/food_orders.csv", mode="w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "order_id",
        "customer_id",
        "order_date",
        "order_value",
        "city"
    ])

    for order_id in range(1, NUM_ORDERS + 1):
        customer_id = random.randint(1, 1200)
        order_date = random_date(START_DATE, END_DATE).strftime("%Y-%m-%d")
        order_value = round(random.uniform(150, 800), 2)
        city = random.choice(CITIES)

        writer.writerow([
            order_id,
            customer_id,
            order_date,
            order_value,
            city
        ])

print("✅ food_orders.csv generated successfully")
