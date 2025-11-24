from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/message")
def message():
    return jsonify({"message": "Hello from ArgoCD!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
