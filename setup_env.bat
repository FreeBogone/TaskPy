@echo off
echo Setting up virtual environment...

REM Create venv if it doesn’t exist
if not exist "venv" (
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo Environment ready!
echo To start the project, run:
echo     venv\Scripts\activate
echo     python main.py
