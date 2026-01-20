import csv
import random

electronics = [
    "Apple iPhone 14",
    "Apple iPhone 14 Pro",
    "Samsung Galaxy S21",
    "Samzung Galaxy S21",  # typo
    "Samsung Galaxy S22",
    "OnePlus 11"
]

fashion = [
    "Nike Air Max Shoes",
    "Adidas Running Shoes",
    "Levi's Blue Jeans",
    "Puma Sports T-Shirt"
]

groceries = [
    "Organic Brown Rice 1kg",
    "Basmati Rice 5kg",
    "Whole Wheat Flour",
    "Sunflower Cooking Oil"
]

all_products = electronics + fashion + groceries

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name"])

    for i in range(1, 501):
        writer.writerow([i, random.choice(all_products)])

print("products.csv created")