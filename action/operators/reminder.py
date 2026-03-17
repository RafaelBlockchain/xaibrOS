from action.operators.registry import register

REMINDERS = []

def create(step):
    REMINDERS.append(step["text"])
    return "recordatorio guardado"

register("reminder.create", create)
