from flask import Flask, jsonify
import random
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # اجازه میده وب اپ روی موبایل بتونه درخواست بده

def analyze_chart():
    signals = ["LONG", "SHORT", "NO TRADE"]
    signal = random.choice(signals)
    entry = round(random.uniform(9.0, 10.0),2)
    stop = round(entry - random.uniform(0.05, 0.15),2)
    target = round(entry + random.uniform(0.1, 0.2),2)
    rr = round((target - entry)/(entry - stop) if stop != entry else 0,2)
    confidence = random.randint(70,95)
    return {
        "signal": signal,
        "entry": entry,
        "stop": stop,
        "target": target,
        "rr": rr,
        "confidence": confidence
    }

@app.route('/analyze', methods=['GET'])
def analyze():
    return jsonify(analyze_chart())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)