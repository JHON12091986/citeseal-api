# api.py - Tu primer API de validación
from flask import Flask, request, jsonify
import json
from validator import validate_tweet

app = Flask(__name__)

@app.route('/validate', methods=['POST'])
def validate():
    try:
        data = request.get_json()
        errors = validate_tweet(data)
        
        if errors:
            return jsonify({"valid": False, "errors": errors}), 400
        else:
            return jsonify({"valid": True, "message": "Tweet válido"}), 200
            
    except Exception as e:
        return jsonify({"valid": False, "error": str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "API de validación de tweets",
        "endpoints": {
            "/validate": "POST - Envía un JSON con 'text' y 'datetime_utc'"
        }
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)