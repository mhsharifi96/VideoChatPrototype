from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip() if request.is_json else ""

    if not user_message:
        return jsonify({"error": "Message is required."}), 400

    return jsonify({"response": "This is a sample response about the video."})


if __name__ == "__main__":
    app.run(debug=True)
