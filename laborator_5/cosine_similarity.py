import json
import re
import numpy as np
import pandas as pd
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. incarcarea dataset-ului
with open("tesco_sample.json", "r", encoding="utf-8") as f:
    products = json.load(f)

df = pd.DataFrame(products)

# pastram doar produsele care au nume si descriere valida
df = df.dropna(subset=["name", "description"]).reset_index(drop=True)
# eliminam duplicatele
df = df.drop_duplicates(subset=["name"]).reset_index(drop=True)

# 2. elimiare tag-uri HTML și preprocesare text
def clean_text(html_text):
    # eliminare tag-uri HTML
    soup = BeautifulSoup(html_text, "html.parser")
    text = soup.get_text(separator=" ")

    # conversie la litere mici
    text = text.lower()

    # eliminare cifre si caractere speciale (pastram doar litere și spații)
    text = re.sub(r"[^a-z\s]", " ", text)

    # eliminare spatii multiple
    text = re.sub(r"\s+", " ", text).strip()
    return text


df["clean_description"] = df["description"].apply(clean_text)

# 3. vectorizare TF-IDF (cu eliminarea stopwords din limba engleză)
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["clean_description"])

print(f"nr. produse analizate: {len(df)}")
print(f"dimensiune vocabular TF-IDF: {len(tfidf.vocabulary_)} cuvinte unice\n")

# 4. calculul matricei Cosine Similarity
cos_sim_matrix = cosine_similarity(tfidf_matrix)

# afisare a matricei de similaritate (primele 5x5 produse)
sim_df = pd.DataFrame(cos_sim_matrix, index=df["name"], columns=df["name"])
print("Matricea Cosine Similarity (primele 5 produse):")
print(sim_df.iloc[:5, :5].round(4))
print("\n" + "=" * 60 + "\n")

# 5. identificarea celor mai similare perechi de produse
pairs = []
num_products = len(df)

for i in range(num_products):
    for j in range(i + 1, num_products):
        pairs.append((cos_sim_matrix[i, j], df.loc[i, "name"], df.loc[j, "name"]))

# sortare după scorul de similaritate
pairs.sort(key=lambda x: x[0], reverse=True)

print("Top 5 cele mai similare perechi de produse:")
for score, prod_a, prod_b in pairs[:5]:
    print(f"Scor: {score:.4f} | '{prod_a}'  <-->  '{prod_b}'")