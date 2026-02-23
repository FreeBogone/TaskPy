from datetime import datetime
import pytz

WEEKDAYS = {
    "monday": 0,
    "tuesday": 1,
    "wednesday": 2,
    "thursday": 3,
    "friday": 4,
    "saturday": 5,
    "sunday": 6,
}

def should_run(schedule: dict, now: datetime) -> bool:
    stype = schedule["type"]

    if stype == "certain_hours":
        current_day = now.strftime("%A")
        current_hour = now.hour

        days = schedule["days"]
        hours = schedule["hours"]

        if days and current_day not in days:
            return False

        if hours and current_hour not in hours:
            return False
        
        return True

    if stype == "daily":
        hour, minute = map(int, schedule["time"].split(":"))
        return now.hour == hour

    if stype == "weekly":
        weekday = WEEKDAYS[schedule["weekday"].lower()]
        hour, minute = map(int, schedule["time"].split(":"))
        return (
            now.weekday() == weekday
            and now.hour == hour
        )

    if stype == "monthly":
        hour, minute = map(int, schedule["time"].split(":"))
        return (
            now.day == schedule["day"]
            and now.hour == hour
        )

    raise ValueError(f"Unknown schedule type: {stype}")
