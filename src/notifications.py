
from datetime import date


def generate_expiry_notifications(records):
    notifications = []

    today = date.today()

    for item in records:
        food_id, food_name, quantity, purchase_date, expiry_date = item

        expiry = date.fromisoformat(expiry_date)
        days_left = (expiry - today).days

        if days_left < 0:
            notifications.append({
                "id": food_id,
                "food": food_name,
                "message": f"{food_name} has expired!",
                "type": "error"
            })

        elif days_left == 0:
            notifications.append({
                "id": food_id,
                "food": food_name,
                "message": f"{food_name} expires today!",
                "type": "warning"
            })

        elif days_left <= 3:
            notifications.append({
                "id": food_id,
                "food": food_name,
                "message": f"{food_name} expires in {days_left} day(s).",
                "type": "warning"
            })

    return notifications
