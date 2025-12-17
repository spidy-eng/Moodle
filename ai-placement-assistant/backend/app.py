from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Compatible model
model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    answers = data.get("answers")

    prompt = f"""
You are an AI placement preparation coach.

Analyze the student answers below and provide:
1. Weak areas with rating (1–5)
2. Strengths
3. FREE learning resources
4. Interview improvement tips

Student Answers:
{answers}

Respond in bullet points.
"""

    response = model.generate_content(prompt)

    return jsonify({
        "analysis": response.text
    })

if __name__ == "__main__":
    app.run(debug=True)
