# app.py
from flask import Flask, request, jsonify
import my_script

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return "OK", 200

@app.route("/run", methods=["POST"])
def run():
    """
    Attendu : JSON du type { "x": 1, "y": 2 }
    Retour : { "result": 3 }
    """
    data = request.get_json(force=True, silent=True) or {}
    x = data.get("x")
    y = data.get("y")

    if x is None or y is None:
        return jsonify({"error": "Champs 'x' et 'y' obligatoires"}), 400

    result = my_script.run_logic(x, y)
    return jsonify({"result": result}), 200

if __name__ == "__main__":
    # Pour les tests en local
    app.run(host="0.0.0.0", port=5000, debug=True)
