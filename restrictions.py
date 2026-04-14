def get_limits(age_group: str):
    if age_group == "Child":
        return 60   # minutes
    elif age_group == "Teen":
        return 120
    elif age_group == "Young Adult":
        return 180
    elif age_group == "Adult":
        return 240
    else:
        return 300


def check_restriction(time_spent: int, limit: int):
    if time_spent > limit:
        return "🚫 App Blocked"
    else:
        return "✅ Allowed"