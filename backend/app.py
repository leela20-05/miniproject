from flask import Flask, request, jsonify
from flask_cors import CORS

from predict import predict_url

app = Flask(__name__)

CORS(app)

@app.route("/")
def home():
    return "Backend Running"

@app.route("/check", methods=["POST"])
def check():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "No URL"
        })

    url = data["url"]

    result = predict_url(url)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)