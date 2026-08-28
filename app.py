"""
Flask web interface for the Support Assistant AIML chatbot.
Run with: python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

from flask import Flask, request, jsonify, render_template
from bot import build_kernel

app = Flask(__name__)
kernel = build_kernel()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat_endpoint():
    user_message = request.json.get("message", "")
    response = kernel.respond(user_message)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)
