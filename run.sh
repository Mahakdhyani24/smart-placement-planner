#!/bin/bash
echo "Compiling Backend..."
javac PlacementServer.java

echo "Starting Backend..."
java PlacementServer &
BACKEND_PID=$!

echo "Starting Frontend..."
python3 serve.py &
FRONTEND_PID=$!

echo "Smart Placement Planner is starting!"
echo "Backend is running on port 8080"
echo "Frontend is running on port 3000"
echo "Open http://localhost:3000 in your browser!"

wait $FRONTEND_PID $BACKEND_PID