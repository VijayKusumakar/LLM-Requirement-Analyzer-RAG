def build_rag_prompt(requirement, retrieved_context):

    context = "\n".join(retrieved_context)

    prompt = f"""
Context:
{context}

Requirement:
{requirement}

Return ONLY JSON.

Example:
{{
  "requirement_type": "Security",
  "actors": ["System"],
  "action": "Encrypt passwords",
  "conditions": ["User login"],
  "priority": "High"
}}

Now generate JSON for the given requirement.
"""

    return prompt