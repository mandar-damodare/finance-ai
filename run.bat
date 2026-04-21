@echo off
echo Starting Finance AI...

start cmd /k uvicorn app:app --reload
timeout /t 4 >nul
start cmd /k streamlit run dashboard.py