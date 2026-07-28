"""
app.py
Flask web server for the Attendance Information Chatbot.
"""

from flask import Flask, render_template, request, jsonify
from chatbot import AttendanceChatbot

app = Flask(__name__)
bot = AttendanceChatbot()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    message = data.get("message", "")
    reply = bot.get_response(message)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
