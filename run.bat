@echo off
echo Starting up virtual environment...
call venv\Scripts\activate

echo Upgrading/installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

python main.py

echo Deactivating Environment...
call deactivate

echo Run Complete