from flask import Flask, render_template, request, jsonify
import random
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAMES_DIR = os.path.join(BASE_DIR, "names")

def load_names(filename):
    path = os.path.join(NAMES_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()
        name_type = data.get("type", "Filipino").lower()
        gender = data.get("gender", "male").lower()
        quantity = int(data.get("quantity", 5))

        if name_type == "filipino":
            first_file = f"filipino_{gender}_names.txt"
            last_file = "filipino_surnames.txt"
        elif name_type == "rpw":
            first_file = f"rpw_{gender}_names.txt"
            last_file = "rpw_surnames.txt"
        else:
            return jsonify({"error": "Invalid name type"}), 400

        first_names = load_names(first_file)
        last_names = load_names(last_file)

        results = [f"{random.choice(first_names)} {random.choice(last_names)}" for _ in range(quantity)]
        return jsonify({"names": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

