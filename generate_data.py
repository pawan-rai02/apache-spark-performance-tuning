import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

N = 20000

# Cities with zip codes
cities_zips = {
    "New York": ["10001", "10002", "10003", "10004", "10005"],
    "Los Angeles": ["90001", "90002", "90003", "90004", "90005"],
    "Chicago": ["60601", "60602", "60603", "60604", "60605"],
    "Houston": ["77001", "77002", "77003", "77004", "77005"],
    "Phoenix": ["85001", "85002", "85003", "85004", "85005"],
    "Philadelphia": ["19101", "19102", "19103", "19104", "19105"],
    "San Antonio": ["78201", "78202", "78203", "78204", "78205"],
    "San Diego": ["92101", "92102", "92103", "92104", "92105"],
    "Dallas": ["75201", "75202", "75203", "75204", "75205"],
    "San Jose": ["95101", "95102", "95103", "95104", "95105"],
}

city_list = list(cities_zips.keys())

# Generate customer dataset
cust_ids = [f"CUST_{i:05d}" for i in range(1, N + 1)]

first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
               "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
               "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
               "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley"]

last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
              "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
              "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
              "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"]

names = [f"{random.choice(first_names)} {random.choice(last_names)}" for _ in range(N)]
ages = np.random.randint(18, 80, size=N)
genders = np.random.choice(["M", "F", "Other"], size=N, p=[0.48, 0.48, 0.04])

# Generate birthdays based on age
current_year = 2026
birthdays = []
for age in ages:
    birth_year = current_year - age
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    birthdays.append(f"{birth_year}-{month:02d}-{day:02d}")

customer_cities = np.random.choice(city_list, size=N)
zips = [random.choice(cities_zips[city]) for city in customer_cities]

customers_df = pd.DataFrame({
    "cust_id": cust_ids,
    "name": names,
    "age": ages,
    "gender": genders,
    "birthday": birthdays,
    "zip": zips,
    "city": customer_cities
})

customers_df.to_csv("customers.csv", index=False)
print(f"Generated customers.csv with {len(customers_df)} records")

# Generate transaction dataset
expense_types = ["Grocery", "Electronics", "Clothing", "Restaurant", "Travel", "Entertainment", "Healthcare", "Utilities"]

txn_ids = [f"TXN_{i:07d}" for i in range(1, N + 1)]
txn_cust_ids = np.random.choice(cust_ids, size=N)

# Generate dates between 2023-01-01 and 2025-12-31
start_date_base = datetime(2023, 1, 1)
end_date_base = datetime(2025, 12, 31)
date_range_days = (end_date_base - start_date_base).days

dates = [start_date_base + timedelta(days=random.randint(0, date_range_days)) for _ in range(N)]
date_strs = [d.strftime("%Y-%m-%d") for d in dates]
years = [d.year for d in dates]
months = [d.month for d in dates]
days = [d.day for d in dates]

# Start and end dates for some validity period
start_dates = [(d - timedelta(days=random.randint(30, 365))).strftime("%Y-%m-%d") for d in dates]
end_dates = [(d + timedelta(days=random.randint(30, 365))).strftime("%Y-%m-%d") for d in dates]

expense_type_choices = np.random.choice(expense_types, size=N)
amounts = np.round(np.random.exponential(scale=50, size=N) + 5, 2)
txn_cities = np.random.choice(city_list, size=N)

transactions_df = pd.DataFrame({
    "cust_id": txn_cust_ids,
    "start_date": start_dates,
    "end_date": end_dates,
    "txn_id": txn_ids,
    "date": date_strs,
    "year": years,
    "month": months,
    "day": days,
    "expense_type": expense_type_choices,
    "amt": amounts,
    "city": txn_cities
})

transactions_df.to_csv("transactions.csv", index=False)
print(f"Generated transactions.csv with {len(transactions_df)} records")

print("\nPreview of customers.csv:")
print(customers_df.head())
print("\nPreview of transactions.csv:")
print(transactions_df.head())
