from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from service import answer_question

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # refuse very large requests


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None
    if request.method == "POST":
        question = request.form.get("question", "")
        result = answer_question(question)
    return render_template("index.html", question=question, result=result)


@app.post("/api/ask")
def api_ask():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        data = {}
    result = answer_question(str(data.get("question", "")))
    return jsonify(result), 200 if result["ok"] else 400


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
