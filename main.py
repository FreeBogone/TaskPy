import yaml
import importlib
from datetime import datetime
import pytz
import logging
from utils import config as cfg
from utils import logger
from scheduler.schedule import should_run
from scheduler.last_run import get_last_run, update_last_run, is_same_window
logger = logger.setup_logging(level=logging.INFO)

def load_config():
    with open("config/config.yaml", "r") as f:
        return yaml.safe_load(f)

def run_task(task_name, task_cfg, now):
    try:
        module = importlib.import_module(task_cfg["module"])
        logger.info(f"Running task: {task_name}")
        module.run(task_cfg.get("params", {}))
        update_last_run(task_name, now)
        logger.info(f"Completed task: {task_name}")
    except Exception as e:
        logger.exception(f"Task failed: {task_name}")

def main():
    config = load_config()
    tz = pytz.timezone(config.get("timezone", "UTC"))
    now = datetime.now(tz)
    testing_mode = config["testing_mode"]

    for task_name, task_cfg in config["tasks"].items():
        if not task_cfg.get("enabled", True):
            continue
        
        schedule = task_cfg["schedule"]

        if not should_run(task_cfg["schedule"], now):
            continue

        if not testing_mode:
            last_run = get_last_run(task_name)

            if is_same_window(schedule, now, last_run):
                logger.info(f"Skipping {task_name}: already ran this window")
                continue

            run_task(task_name, task_cfg, now)
        else:
            run_task(task_name, task_cfg, now)

if __name__ == "__main__":
    main()