
import math

# =====================================
# 1. CREATE DOCUMENTS
# =====================================

documents = {
    "D1": {
        "text": "Python is a popular programming language.",
        "vector": [0.9, 0.2, 0.1, 0.0, 0.0]
    },
    "D2": {
        "text": "Python is used for data analysis and automation.",
        "vector": [0.8, 0.3, 0.4, 0.0, 0.0]
    },
    "D3": {
        "text": "Artificial intelligence enables intelligent machines.",
        "vector": [0.1, 0.9, 0.5, 0.0, 0.0]
    },
    "D4": {
        "text": "AI systems understand language and recognize images.",
        "vector": [0.0, 0.9, 0.4, 0.0, 0.0]
    },
    "D5": {
        "text": "Machine learning helps computers learn from data.",
        "vector": [0.2, 0.5, 0.9, 0.0, 0.0]
    },
    "D6": {
        "text": "Deep learning is an important machine learning technique.",
        "vector": [0.1, 0.6, 0.9, 0.0, 0.0]
    },
    "D7": {
        "text": "Football is a popular international sport.",
        "vector": [0.0, 0.0, 0.0, 0.9, 0.1]
    },
    "D8": {
        "text": "Cricket is played by teams around the world.",
        "vector": [0.0, 0.0, 0.0, 0.8, 0.1]
    },
    "D9": {
        "text": "Travel allows people to explore new countries.",
        "vector": [0.0, 0.0, 0.0, 0.1, 0.9]
    },
    "D10": {
        "text": "Tourism includes hotels, transport and sightseeing.",
        "vector": [0.0, 0.0, 0.0, 0.2, 0.8]
    }
}


# =====================================
# 2. COSINE SIMILARITY FUNCTION
# =====================================

def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a ** 2 for a in vector_a))
    magnitude_b = math.sqrt(sum(b ** 2 for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


# =====================================
# 3. ACCEPT QUERY VECTOR
# =====================================

print("\n===============================")
print("  DOCUMENT SIMILARITY ANALYZER")
print("===============================")

print("\nEnter 5 values:")
print("Python, AI, Machine Learning, Sports, Travel")


# =====================================
# 4. ACCEPT QUERY VECTOR WITH VALIDATION
# =====================================

try:
    query = input("Enter query vector: ")

    query_vector = [float(x.strip())
                    for x in query.split(",")]

    if len(query_vector) != 5:
        raise ValueError("Enter exactly 5 values.")

    if not all(math.isfinite(x) for x in query_vector):
        raise ValueError("Values must be finite numbers.")

except ValueError as e:
    print("Invalid input:", e)
    raise SystemExit


# =====================================
# 5. COMPARE QUERY WITH DOCUMENTS
# =====================================

similarity_results = []

for doc_id, doc in documents.items():

    score = cosine_similarity(
        query_vector,
        doc["vector"]
    )

    similarity_results.append(
        (doc_id, doc["text"], score)
    )


# =====================================
# 6. RANK DOCUMENTS
# =====================================

similarity_results.sort(
    key=lambda x: x[2],
    reverse=True
)


# =====================================
# 7. DISPLAY TOP 3 RESULTS
# =====================================

print("\n============== TOP 3 MOST SIMILAR DOCUMENTS ==============")

for rank, result in enumerate(similarity_results[:3], 1):

    doc_id, text, score = result

    print(f"\nRank: {rank}")
    print("Document ID:", doc_id)
    print("Document:", text)
    print("Similarity:", round(score, 4))


# =====================================
# 8. CREATE SIMILARITY MATRIX
# =====================================

print("\nDOCUMENT SIMILARITY MATRIX")
print("-----------------------------------------------------------------------------")

doc_ids = list(documents.keys())

print("      ", end="")

for doc_id in doc_ids:
    print(f"{doc_id:>7}", end="")

print()

for id_a in doc_ids:

    print(f"{id_a:<7}", end="")

    for id_b in doc_ids:

        score = cosine_similarity(
            documents[id_a]["vector"],
            documents[id_b]["vector"]
        )

        print(f"{score:7.2f}", end="")

    print()

print("\n==================================")
print(" Analysis Completed Successfully!")
print("==================================")
