from flask import Flask, render_template, request, jsonify
from chatbot import search_structured

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    result = search_structured(user_message)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
