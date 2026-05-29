from vector_store import search_similar_requirements

query = "secure user credentials"

results = search_similar_requirements(query)

print(results)