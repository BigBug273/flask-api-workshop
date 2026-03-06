from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to your maybe not first API!"

@app.route("/hello")
def hello():
    return jsonify({"message": "Hello World!"})

@app.route("/user/<name>")
def user(name):
    return {"username": name}

if __name__ == "__main__":
    app.run(debug=True)