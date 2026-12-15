"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)


NAMA_KELOMPOK = "Kelompok 1 - FoodGo"


@app.route("/")
def index():
    waktu_server = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h1>{NAMA_KELOMPOK}</h1><p>Waktu server saat ini: {waktu_server}</p>"


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.datetime.now().isoformat()
    })


if __name__ == "__main__":
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
