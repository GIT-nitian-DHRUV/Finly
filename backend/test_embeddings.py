
from services.embedding_service import generate_embedding


text = "Finly is an AI-powered investor intelligence platform."

vector = generate_embedding(text)

print("Embedding generated successfully")
print("Vector dimensions:", len(vector))
print("First five values:", vector[:5])
print("Last five values:", vector)