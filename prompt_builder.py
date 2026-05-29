def build_prompt(requirement):

    prompt = f"""
You are an AI system for software requirement analysis.

Analyze the software requirement below.

Requirement:
{requirement}

Identify:
- the PRIMARY system action
- the actor performing the PRIMARY action
- triggering conditions

Return ONLY valid JSON.

Use EXACTLY this schema:

{{
    "requirement_type": "string",
    "actors": ["string"],
    "action": "string",
    "conditions": ["string"],
    "priority": "string"
}}

Rules:
- actors must contain the entity performing the PRIMARY action
- action must describe the PRIMARY system behavior
- conditions must describe triggering events
- priority must be one of:
  Low, Medium, High
- do not include explanations
- do not include markdown
- do not add extra fields
"""

    return prompt