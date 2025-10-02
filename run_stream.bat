@echo off
echo Starting Real-time Speech Transcriber...
call .\.venv\Scripts\activate
python stream_transcribe.py
pause
