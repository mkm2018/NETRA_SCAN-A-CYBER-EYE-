from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "NETRA SCAN Running"


@app.route("/scan-url", methods=["POST"])
def scan_url():

    data = request.get_json()

    url = data.get("url")

    return jsonify({
        "message": f"Scanning started for {url}"
    })


if __name__ == "__main__":
    app.run(debug=True)