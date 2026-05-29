def validate_output(data):

    required_fields = [
        "requirement_type",
        "actors",
        "action",
        "conditions",
        "priority"
    ]

    # Check missing fields
    for field in required_fields:

        if field not in data:
            return False, f"Missing field: {field}"

    # Check empty values
    for field in required_fields:

        if not data[field]:
            return False, f"Empty field: {field}"

    # Validate priority
    valid_priorities = [
        "Low",
        "Medium",
        "High"
    ]

    if data["priority"] not in valid_priorities:

        return False, "Invalid priority"

    return True, "Valid Output"

    if data["actors"][0] != "System":

        return False, "Actor must be System"

def correct_actor(data):

    action = data["action"].lower()

    if "lock" in action:

        data["actors"] = ["System"]

    return data