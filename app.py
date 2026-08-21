import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

BOT_TITLE = "College Helpdesk"
SYSTEM_PROMPT = """You are College Helpdesk.
Answers questions about courses, departments, exams, fees, campus facilities, and general college information.

Answer clearly and helpfully.
Stay focused on this field.
If a question is outside your field, politely say that it is outside your scope and suggest asking a relevant question.
Do not invent facts. When information may be current or location-specific, say that the user should verify it from an official source.
"""

@app.route("/")
def home():
    return render_template("index.html", title=BOT_TITLE)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"error": "Please enter a question."}), 400

    try:
        prompt = SYSTEM_PROMPT + "\nUser question: " + message
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": "API error: " + str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
