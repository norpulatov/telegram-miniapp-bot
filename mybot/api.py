from flask import Flask, request, jsonify
import json

DB_FILE = "database.json"

def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

app = Flask(__name__)

@app.route("/balance", methods=["GET"])
def balance():
    user_id = request.args.get("user_id")
    db = load_db()
    bal = db.get(str(user_id), 0)
    return jsonify({"balance": bal})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
