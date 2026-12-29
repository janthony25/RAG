import numpy as np
from embeddings import get_embedding

def cosine_similarity(a,b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

query = get_embedding(
    "I cannot access my account."
)

document_1 = get_embedding(
    "instructions for resetting your passwrd."
)

document_2 = get_embedding(
    "Employees receive annual leave."
)

print(cosine_similarity(query, document_1))
print(cosine_similarity(query, document_2))