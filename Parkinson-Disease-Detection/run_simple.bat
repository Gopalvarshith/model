@echo off
echo ========================================
echo Parkinson's Disease Detection Web App
echo (Simple Version - Auto-trains model)
echo ========================================
echo.
echo Starting Flask server...
echo This will take ~10 seconds to train the model
echo.
echo The application will be available at:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app_simple.py

pause
