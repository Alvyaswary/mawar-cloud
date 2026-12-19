
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🌹 Halo, aku Mawar!</h1>
    <p>Selamat datang di Mawar Cloud.</p>
    <p>Rumah cloud pertamaku sedang dibangun.</p>
    """

@app.route("/health")
def health():
    return jsonify(status="online", assistant="Mawar")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
