def create_plan(intent):
    if intent["intent"] == "math.add":
        return {"steps": [{"op": "math.add", "a": intent["a"], "b": intent["b"]}]}

    if intent["intent"] == "reminder.create":
        return {"steps": [{"op": "reminder.create", "text": intent["text"]}]}

    return {"steps": []}
