from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def get_embedding(text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding

sentences = [
    "How do I reset my password?",
    "I forgot my login details.",
    "How do I request annual leave?",
    "Where is the nearest restaurant?"
]

for sentence in sentences:
    embedding = get_embedding(sentence)


print(sentence)
print(embedding[:10])  # Print the first 10 dimensions of the embedding
print(len(embedding))  # Print the length of the embedding vector
print("-----")