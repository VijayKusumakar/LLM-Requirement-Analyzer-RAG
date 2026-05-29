from rag_pipeline import run_rag_pipeline

requirement = """
The application shall protect sensitive user credentials.
"""

result = run_rag_pipeline(requirement)

print("\nFINAL OUTPUT:\n")
print(result)