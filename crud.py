import models
def add_usage(db, user_id, app_name, time_spent, addiction, status):

    usage = models.Usage(
        user_id=user_id,
        app_name=app_name,
        time_spent=time_spent,
        addiction_level=addiction,
        status=status
    )

    db.add(usage)
    db.commit()
    db.refresh(usage)
    return usage