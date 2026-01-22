import pandas as pd
import json
import mysql.connector
from sklearn.feature_extraction.text import TfidfVectorizer

# Load CSV
df = pd.read_csv("data/products.csv")

# Create TF-IDF vectors
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(df["product_name"]).toarray()

# MySQL connection (CHANGE PASSWORD)
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="products_db"
)

cursor = conn.cursor()

# Insert vectors into MySQL
for i, row in df.iterrows():
    cursor.execute(
        "INSERT INTO products_vectors (product_id, product_name, vector) VALUES (%s, %s, %s)",
        (
            int(row["product_id"]),
            row["product_name"],
            json.dumps(vectors[i].tolist())
        )
    )

conn.commit()
cursor.close()
conn.close()

print("✅ Vectors inserted into MySQL successfully")
