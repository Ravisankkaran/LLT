from flask import Flask, request, jsonify, send_file
import numpy as np
import joblib
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route('/')
def home():
    # Serve the frontend
    return send_file("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json['features']
        data = np.array(data).reshape(1, -1)
        data = scaler.transform(data)
        
        prediction = model.predict(data)[0]
        
        return jsonify({
            "prediction": int(prediction),
            "result": "Diabetic" if prediction == 1 else "Not Diabetic"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=10000)
