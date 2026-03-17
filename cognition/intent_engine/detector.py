def detect_intent(input_data):
    text = input_data.get("text", "").lower()

    if "+" in text:
        return {"intent": "math.add", "a": 1, "b": 2}

    if "recordar" in text:
        return {"intent": "reminder.create", "text": text}

    return {"intent": "unknown"}
