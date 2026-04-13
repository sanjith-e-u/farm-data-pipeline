from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

DATA_PATH = "dataset/processed_data.csv"

@app.route('/')
def home():
    return "Farm Data API is running! Use /farm-insights"

@app.route('/farm-insights', methods=['GET'])
def farm_insights():
    try:
        df = pd.read_csv(DATA_PATH).head(10).round(2)

        return jsonify({
            "status": "success",
            "data": df.to_dict(orient='records')
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)