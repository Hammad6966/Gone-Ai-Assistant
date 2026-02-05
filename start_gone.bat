@echo off
E:
cd "\Eon\eon-assistant"
call venv\Scripts\activate

:: Using normal 'python' for now so you can see errors
start "" python main.py

exit