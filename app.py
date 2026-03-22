from flask import Flask, render_template, request, jsonify
from utils.ai_handler import generate_reply

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    email_text = data.get("email")
    tone = data.get("tone")

    if not email_text:
        return jsonify({"reply": "Please enter an email."})

    reply = generate_reply(email_text, tone)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)