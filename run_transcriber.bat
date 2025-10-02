@echo off
echo Starting Speech Transcriber...
call .\.venv\Scripts\activate
python transcribe_translate.py
pause
