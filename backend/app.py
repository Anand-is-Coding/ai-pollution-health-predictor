from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))

@app.route("/")
def home():
    return "AI Pollution Predictor Backend Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    features = [[
        data["pm25"],
        data["pm10"],
        data["no2"],
        data["co"],
        data["so2"]
    ]]

    prediction = model.predict(features)[0]

    return jsonify({
        "health_risk": prediction
    })

if __name__ == "__main__":
    app.run(debug=True)