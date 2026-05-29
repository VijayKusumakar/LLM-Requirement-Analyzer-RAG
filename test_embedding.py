from embedding_service import generate_embedding

text = "Encrypt user passwords"

embedding = generate_embedding(text)

print(embedding)