from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model and preprocessor
model = joblib.load("models/model.pkl")
preprocessor = joblib.load("models/preprocessor.pkl")

@app.route("/")
def home():
    return "Student Performance Prediction API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])

        # Preprocess input
        X_processed = preprocessor.transform(df)

        # Predict
        pred = model.predict(X_processed)[0]
        prob = model.predict_proba(X_processed)[0][1]

        return jsonify({
            "prediction": "Pass" if pred == 1 else "Fail",
            "probability": round(prob * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
