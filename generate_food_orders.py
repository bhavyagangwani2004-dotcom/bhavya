import csv
import random
from datetime import datetime, timedelta

# Configuration
NUM_ORDERS = 5000
CITIES = ["Pune", "Mumbai", "Bangalore", "Delhi", "Hyderabad"]
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Helper function to generate random date
def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

# Open CSV file
with open("food_orders.csv", mode="w", newline="") as file:
    writer = csv.writer(file)

    # Write header
    writer.writerow([
        "order_id",
        "customer_id",
        "order_date",
        "order_value",
        "city"
    ])

    # Generate data
    for order_id in range(1, NUM_ORDERS + 1):
        customer_id = random.randint(1, 1200)  # repeat customers
        order_date = random_date(START_DATE, END_DATE).strftime("%Y-%m-%d")
        order_value = round(random.uniform(150, 800), 2)  # realistic order values
        city = random.choice(CITIES)

        writer.writerow([
            order_id,
            customer_id,
            order_date,
            order_value,
            city
        ])

print("✅ food_orders.csv generated successfully")
