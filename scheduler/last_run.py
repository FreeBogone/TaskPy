import yaml
from pathlib import Path
from datetime import datetime

LAST_RUN_FILE = Path("scheduler/last_run.yaml")

def is_same_window(schedule, now, last_run):
    if last_run is None:
        return False

    stype = schedule["type"]

    if stype == "hourly":
        return (
            now.year == last_run.year
            and now.month == last_run.month
            and now.day == last_run.day
            and now.hour == last_run.hour
        )
    
    if stype == "certain_hours":
        return (
            now.year == last_run.year
            and now.month == last_run.month
            and now.day == last_run.day
            and now.hour == last_run.hour
        )

    if stype == "daily":
        return now.date() == last_run.date()

    if stype == "weekly":
        return now.isocalendar()[:2] == last_run.isocalendar()[:2]

    if stype == "monthly":
        return now.year == last_run.year and now.month == last_run.month

    return False

def load_last_run():
    if not LAST_RUN_FILE.exists():
        return {}

    with open(LAST_RUN_FILE, "r") as f:
        return yaml.safe_load(f) or {}

def save_last_run(last_run):
    LAST_RUN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LAST_RUN_FILE, "w") as f:
        yaml.safe_dump(last_run, f)

def get_last_run(task_name):
    last_run = load_last_run()
    ts = last_run.get(task_name)
    return datetime.fromisoformat(ts) if ts else None

def update_last_run(task_name, run_time: datetime):
    last_run = load_last_run()
    last_run[task_name] = run_time.isoformat(timespec="seconds")
    save_last_run(last_run)
