
from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

app = Flask(__name__)

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Gemini model
MODEL_NAME = "gemini-3.5-flash-lite"


@app.route("/")
def hello_world():
    return render_template("index.html")


# Ask Anything
@app.route("/ask", methods=["POST"])
def ask():
    try:
        question = request.form.get("question", "").strip()

        if not question:
            return jsonify({"error": "Question is required"}), 400

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction="Act like a helpful personal assistant.",
                temperature=0.7,
                max_output_tokens=512
            )
        )

        answer = response.text.strip()

        return jsonify({"response": answer}), 200

    except Exception as e:
        print("Ask Error:", str(e))
        return jsonify({"error": str(e)}), 500


# Email Summarizer
@app.route("/summarize", methods=["POST"])
def summarize():
    try:
        email_text = request.form.get("email", "").strip()

        if not email_text:
            return jsonify({"error": "Email content is required"}), 400

        prompt = (
            "Summarize the following email in 2-3 sentences:\n\n"
            + email_text
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="Act like an expert email assistant.",
                temperature=0.3,
                max_output_tokens=512
            )
        )

        summary = response.text.strip()

        return jsonify({"response": summary}), 200

    except Exception as e:
        print("Summarize Error:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
