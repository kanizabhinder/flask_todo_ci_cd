from flask import Flask, jsonify, request

app = Flask(__name__)

todos = []

@app.route("/", methods=["GET"])
def health():
    return {"status": "ok"}, 200

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.json
    todos.append(data["task"])
    return {"message": "Added"}, 201
