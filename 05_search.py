import numpy as np
from embeddings import get_embedding

documents = [
    "Employees can carry over five leave days.",
    "Passwords must be reset every 90 days.",
    "Remote work is allowed twice a week.",
    "Expense claims require a receipt.",
    "New employees receive a company laptop."
]

def similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

document_vectors = [
    {
        "text": doc,
        "vector": get_embedding(doc)
    }
    for doc in documents
]

def search(query, top_k=3):
    query_vector = get_embedding(query)

    results = [
        {
            "text": doc["text"],
            "score": float(
                similarity(query_vector, doc["vector"])
            )
        }
        for doc in document_vectors
    ]

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )[:top_k]

results = search(
    "Can I work from home?"
)

for result in results:
    print(result)