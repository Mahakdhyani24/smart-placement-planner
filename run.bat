@echo off
echo Compiling Backend...
javac PlacementServer.java

echo Starting Frontend and Backend...
start cmd /k "python serve.py"
start cmd /k "java PlacementServer"

echo.
echo ==============================================
echo Smart Placement Planner is starting!
echo Backend is running on port 8080
echo Frontend is running on port 3001
echo Open http://localhost:3001 in your browser!
echo ==============================================
echo.

pause