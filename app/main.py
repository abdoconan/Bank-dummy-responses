from flask import Flask, request, jsonify
import jwt
import datetime

app = Flask(__name__)

SECRET_KEY = "mock-secret-key"


def generate_token():
    payload = {
        "sub": "mock-user",
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1),
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


@app.route("/gateway/cibProfile/v1.0/getToken", methods=["GET"])
def get_token():
    return jsonify({
        "access_token": generate_token()
    })


@app.route("/gateway/security/getJsonWebToken", methods=["POST"])
def get_json_web_token():
    return jsonify({
        "access_token": generate_token()
    })


@app.route("/gateway/ACHPayments/1.0/sendTransaction", methods=["POST"])
def send_transaction():
    return jsonify({
        "ResponseCode": 8000
    })


@app.route("/gateway/ACHPayments/1.0/getStatus", methods=["GET"])
def get_status():
    return jsonify({
        "ResponseCode": 8000
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5015)