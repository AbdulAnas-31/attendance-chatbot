# Attendance Information Chatbot

A simple web-based chatbot (Flask + Python) that answers questions about
student attendance using a CSV dataset. Ask it about a student's attendance
percentage, who was absent on a given date, or a class-wise summary.

## Project Structure

```
attendance-chatbot/
├── app.py                # Flask app / routes
├── chatbot.py            # Chatbot intent logic
├── requirements.txt
├── .gitignore
├── data/
│   └── attendance.csv    # Sample attendance records
├── templates/
│   └── index.html        # Chat UI
└── static/
    ├── style.css
    └── script.js
```

## Example Questions

- "What is the attendance of Aarav Sharma?"
- "Attendance percentage of roll number 103"
- "Show absentees on 2026-07-22"
- "Attendance summary for 10A"
- "help"

## Setup & Run (VS Code)

1. Open the folder `attendance-chatbot` in VS Code.
2. Open a terminal in VS Code (`` Ctrl+` ``) and create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it:

   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the app:

   ```bash
   python app.py
   ```

6. Open your browser at `http://127.0.0.1:5000`.

## Customizing the Data

Edit `data/attendance.csv` to add your own students/classes. Columns:
`roll_no, name, class, date, status` (status is `Present` or `Absent`).

## Pushing to GitHub

See the commands provided separately for initializing git and pushing this
project to a new GitHub repository.
