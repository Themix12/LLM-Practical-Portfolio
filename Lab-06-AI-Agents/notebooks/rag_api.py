from flask import Flask, request, jsonify
from rag_pipeline import ask_question

app = Flask(__name__)

@app.route("/rag", methods=["POST"])
def rag_search():
    data = request.get_json()
    question = data.get("question", "")

    if not question.strip():
        return jsonify({"error": "Question is required"}), 400

    answer = ask_question(question)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)