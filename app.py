from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# SECURITY LOGGING: In cyber, logs are your best friend.
# We log to 'access.log' so our Defender script can read it.
logging.basicConfig(
    filename='access.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    # MOCK DATABASE: The correct credentials
    if username == "admin" and password == "cyber_pro_2026":
        logging.info(f"SUCCESS: Login for {username} from {request.remote_addr}")
        return jsonify({"status": "success"}), 200
    else:
        # We log every failure. This is what the Defender looks for.
        logging.warning(f"FAILURE: Login attempt for {username} from {request.remote_addr}")
        return jsonify({"status": "failed"}), 401

if __name__ == "__main__":
    print("[*] Starting Vulnerable Server on http://127.0.0.1:5000")
    app.run(port=5000)