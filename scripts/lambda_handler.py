import json
import mysql.connector
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def lambda_handler(event, context=None):
    query = event.get("query")

    if not query:
        return {"error": "Query is required"}

    # Load products
    df = pd.read_csv("data/products.csv")

    # Fit TF-IDF again (same logic as embedding step)
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(df["product_name"]).toarray()

    query_vector = vectorizer.transform([query]).toarray()

    # Cosine similarity
    scores = cosine_similarity(query_vector, vectors)[0]

    df["score"] = scores
    top_results = df.sort_values("score", ascending=False).head(5)

    return {
        "query": query,
        "results": top_results[["product_id", "product_name", "score"]].to_dict(orient="records")
    }

# Local testing
if __name__ == "__main__":
    print(lambda_handler({"query": "iphone 14"}))
