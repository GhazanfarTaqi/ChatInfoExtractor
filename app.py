from flask import Flask, render_template,request, jsonify
from model.model import extract
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def process():

    history = request.form["history"]

    response = extract(history)

    return jsonify({
        "result": response
    })


if __name__ == "__main__":
    app.run(debug=True)