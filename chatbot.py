"""
chatbot.py
Core logic for the Attendance Information Chatbot.
Rule / keyword based intent matching over an attendance CSV dataset.
"""

import re
import pandas as pd
from datetime import datetime

DATA_PATH = "data/attendance.csv"


class AttendanceChatbot:
    def __init__(self, data_path: str = DATA_PATH):
        self.data_path = data_path
        self.df = pd.read_csv(data_path)
        self.df["name_lower"] = self.df["name"].str.lower()

    def reload(self):
        """Reload the CSV in case the data changed."""
        self.df = pd.read_csv(self.data_path)
        self.df["name_lower"] = self.df["name"].str.lower()

    # ---------- Helper lookups ----------

    def _find_by_name_or_roll(self, text: str):
        """Try to find a student mentioned in the text by name or roll number."""
        roll_match = re.search(r"\b(\d{2,6})\b", text)
        if roll_match:
            roll_no = int(roll_match.group(1))
            student = self.df[self.df["roll_no"] == roll_no]
            if not student.empty:
                return student

        for name in self.df["name"].unique():
            if name.lower() in text.lower():
                return self.df[self.df["name"] == name]

        return None

    def _percentage(self, student_df: pd.DataFrame) -> float:
        total = len(student_df)
        present = len(student_df[student_df["status"].str.lower() == "present"])
        return round((present / total) * 100, 2) if total else 0.0

    # ---------- Intent handlers ----------

    def handle_student_attendance(self, text: str) -> str:
        student = self._find_by_name_or_roll(text)
        if student is None:
            return ("I couldn't find that student. Please provide a valid name "
                     "or roll number.")
        name = student.iloc[0]["name"]
        roll_no = student.iloc[0]["roll_no"]
        pct = self._percentage(student)
        present_days = len(student[student["status"].str.lower() == "present"])
        total_days = len(student)
        return (f"{name} (Roll No: {roll_no}) has an attendance of {pct}% "
                f"({present_days}/{total_days} days present).")

    def handle_absentees(self, text: str) -> str:
        date_match = re.search(r"\d{4}-\d{2}-\d{2}", text)
        if date_match:
            date = date_match.group(0)
        else:
            date = self.df["date"].max()

        day_df = self.df[self.df["date"] == date]
        absentees = day_df[day_df["status"].str.lower() == "absent"]
        if absentees.empty:
            return f"No absentees recorded on {date}."
        names = ", ".join(f"{r['name']} (Roll {r['roll_no']})"
                           for _, r in absentees.iterrows())
        return f"Absentees on {date}: {names}."

    def handle_class_summary(self, text: str) -> str:
        class_match = re.search(r"\b(10a|10b|10A|10B)\b", text, re.IGNORECASE)
        if not class_match:
            return "Please mention a class, e.g. 'attendance summary for 10A'."
        class_name = class_match.group(1).upper()
        class_df = self.df[self.df["class"].str.upper() == class_name]
        if class_df.empty:
            return f"No records found for class {class_name}."

        summary = []
        for roll_no, group in class_df.groupby("roll_no"):
            name = group.iloc[0]["name"]
            pct = self._percentage(group)
            summary.append(f"{name}: {pct}%")
        return f"Attendance summary for class {class_name}: " + "; ".join(summary)

    def handle_greeting(self) -> str:
        return ("Hello! I'm your Attendance Chatbot. You can ask me things like:\n"
                "- 'What is the attendance of Aarav Sharma?'\n"
                "- 'Show absentees on 2026-07-22'\n"
                "- 'Attendance summary for 10A'\n"
                "- 'Attendance percentage of roll number 103'")

    def handle_help(self) -> str:
        return self.handle_greeting()

    # ---------- Main entry point ----------

    def get_response(self, message: str) -> str:
        text = message.strip().lower()

        if not text:
            return "Please type a question about attendance."

        if any(word in text for word in ["hi", "hello", "hey"]) and len(text) < 20:
            return self.handle_greeting()

        if "help" in text:
            return self.handle_help()

        if "absent" in text and ("who" in text or "list" in text or "show" in text):
            return self.handle_absentees(text)

        if "summary" in text or "class" in text:
            return self.handle_class_summary(text)

        if "attendance" in text or "percentage" in text or "present" in text:
            return self.handle_student_attendance(text)

        return ("I didn't quite understand that. Try asking about a student's "
                "attendance, absentees on a date, or a class summary. Type "
                "'help' to see examples.")
