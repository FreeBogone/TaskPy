# TaskPy

TaskPy is a lightweight Python scheduler for running custom task modules on a recurring schedule (hourly/daily/weekly/monthly patterns), with support utilities for email and database access.

## What this repo does

At runtime, [`main.main`](main.py):

1. Loads YAML configuration from [config/config.yaml](config/config.yaml)
2. Resolves timezone
3. Loops through `tasks`
4. Uses [`scheduler.schedule.should_run`](scheduler/schedule.py) to decide if each task should run now
5. Prevents duplicate runs in the same schedule window using [`scheduler.last_run.get_last_run`](scheduler/last_run.py) and [`scheduler.last_run.is_same_window`](scheduler/last_run.py) (when `testing_mode: false`)
6. Dynamically imports and executes each task module (`module.run(params)`)

Example task:
- [tasks/test.py](tasks/test.py) → [`tasks.test.run`](tasks/test.py)

---

## Repository structure

- [main.py](main.py)  
  Main scheduler loop and task execution.
- [config/config.yaml](config/config.yaml)  
  All runtime config: timezone, testing mode, SMTP, datasources, tasks.
- [scheduler/schedule.py](scheduler/schedule.py)  
  Schedule matching logic.
- [scheduler/last_run.py](scheduler/last_run.py)  
  Last-run persistence in [scheduler/last_run.yaml](scheduler/last_run.yaml).
- [tasks/](tasks/)  
  Task modules (`run(params)` convention).
- [utils/](utils/)  
  Shared helpers:
  - [utils/logger.py](utils/logger.py)
  - [utils/email.py](utils/email.py)
  - [utils/datasource.py](utils/datasource.py)
  - [utils/date.py](utils/date.py)
  - [utils/config.py](utils/config.py)
- [queries/](queries/)  
  SQL files (currently empty).
- [templates/](templates/)  
  Email/report templates (currently empty).
- [adhoc/](adhoc/)  
  One-off scripts.
- [logs/](logs/)  
  Runtime logs.
- [setup_env.bat](setup_env.bat)  
  First-time environment setup.
- [run.bat](run.bat)  
  Runtime launcher (used by Windows Scheduled Task).

---

## Configuration guide

Edit [config/config.yaml](config/config.yaml).

### Global settings

- `timezone`: IANA timezone (example: `"America/Chicago"`)
- `testing_mode`:
  - `true` → run whenever schedule matches; skip last-run dedupe
  - `false` → dedupe via [scheduler/last_run.yaml](scheduler/last_run.yaml)

### SMTP settings

Used by [`utils.email.send_mail`](utils/email.py):

- `smtp_sources.smtp_source_1.server`
- `smtp_sources.smtp_source_1.port`

### Datasource settings

Used by functions in [utils/datasource.py](utils/datasource.py).  
Keep connection strings under `datasources`.

### Task settings

Each task under `tasks:` supports:

- `enabled`: `true/false`
- `module`: import path (example: `"tasks.test"`)
- `schedule`: schedule object
- `params`: dictionary passed to `module.run(params)`

---

## Supported schedule types

In [`scheduler.schedule.should_run`](scheduler/schedule.py):

1. `certain_hours`
   - `days`: list of weekday names (`Monday`, `Tuesday`, ...)
   - `hours`: list of integers (`0`–`23`)
2. `daily`
   - `time`: `"HH:MM"` (currently checks hour only)
3. `weekly`
   - `weekday`: string weekday
   - `time`: `"HH:MM"` (currently checks hour only)
4. `monthly`
   - `day`: day of month
   - `time`: `"HH:MM"` (currently checks hour only)

> Note: `hourly` exists in [`scheduler.last_run.is_same_window`](scheduler/last_run.py) but is not implemented in [`scheduler.schedule.should_run`](scheduler/schedule.py). Use `certain_hours` for now unless code is extended.

---

## Local setup

1. Install Python 3.x.
2. From repo root run:

```bat
setup_env.bat
```

This creates `venv` and installs [requirements.txt](requirements.txt).

---

## Run manually

```bat
run.bat
```

---

## Deploy on Windows server/PC (Scheduled Task)

### 1) Copy repo and configure

- Place repo in target path, e.g. `C:\TaskPy`
- Edit [config/config.yaml](config/config.yaml) for:
  - timezone
  - testing mode (`false` for production)
  - SMTP values
  - datasource strings
  - task schedules and params

### 2) Prepare environment once

```bat
setup_env.bat
```

### 3) Test manually once

```bat
run.bat
```

Confirm:
- logs written to [logs/](logs/)
- expected tasks execute
- email/database connectivity works

### 4) Create scheduled task

Use script in [deploy/create-scheduled-task.bat](deploy/create-scheduled-task.bat):

```bat
deploy\create-scheduled-task.bat
```

Optional:
```bat
deploy\create-scheduled-task.bat "TaskPy Hourly" "C:\TaskPy"
```

### 5) Verify task

```bat
schtasks /Query /TN "TaskPy Hourly Scheduler" /V /FO LIST
```

---

## Operational notes

- [run.bat](run.bat) currently runs `pip install -r requirements.txt` every run. For strict production, consider removing that step after initial setup.
- [scheduler/last_run.yaml](scheduler/last_run.yaml) stores task run timestamps.
- Logs are handled by [`utils.logger.get_logger`](utils/logger.py) and [`utils.logger.setup_logging`](utils/logger.py).