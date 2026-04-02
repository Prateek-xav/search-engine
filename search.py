import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
df=pd.read_csv("crawler_data.csv")
document=df["content"].fillna("").tolist()
urls=df["url"].to_list()
vectorizer= TfidfVectorizer(stop_words="english")
tfidf_matrix=vectorizer.fit_transform(document)
while True:
    try:
        query = input("\nSearch (type 'exit'): ")
    except KeyboardInterrupt:
        print("\nExiting safely...")
        break

    if query.lower() == "exit":
        break

    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, tfidf_matrix)

    top_indices = np.argsort(similarities[0])[::-1][:5]

    print("\nTop Results:\n")

    for i in top_indices:
        print("URL:", urls[i])
        print("Score:", similarities[0][i])
        print("-" * 50)