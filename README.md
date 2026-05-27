# Smart Placement Planner — No Maven, No Spring Boot

## Requirements
- Java JDK installed (NOT just JRE)
- Check: open CMD and type `javac -version`
- If not installed: https://www.oracle.com/java/technologies/downloads/

---

## HOW TO RUN (Windows)

1. Double-click `run.bat`  
   OR open CMD in this folder and type:
   ```
   run.bat
   ```

2. Wait for:
   ```
   Smart Placement Planner - STARTED
   http://localhost:8080
   ```

3. Open `frontend\index.html` in your browser (just double-click it)

4. Done! Use the app.

---

## HOW TO RUN (Linux / Mac)

```bash
bash run.sh
```

Then open `frontend/index.html` in your browser.

---

## Manual commands (if scripts don't work)

```cmd
javac PlacementServer.java
java PlacementServer
```

---

## Project Files

```
placement-no-maven/
├── PlacementServer.java   ← Entire backend in ONE file
├── run.bat                ← Double-click to run (Windows)
├── run.sh                 ← Run on Linux/Mac
└── frontend/
    └── index.html         ← Full UI (open in browser)
```

## API Endpoints

| Method | URL | What it does |
|--------|-----|-------------|
| POST | /api/student/add | Register student |
| GET  | /api/student/get?email=x | Search student |
| GET  | /api/students | All students |
| POST | /api/company/add | Add company |
| POST | /api/interview/add | Push interview round (Stack) |
| POST | /api/interview/complete | Pop interview round (Stack) |
| POST | /api/mocktest/schedule | Schedule test (Queue enqueue) |
| POST | /api/mocktest/start | Start next test (Queue dequeue) |
