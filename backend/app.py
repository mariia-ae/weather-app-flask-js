from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv


load_dotenv()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "fronteend", "dist")

app = Flask(
    __name__,
    static_folder="../frontend/dist",
    static_url_path=""
)
API_KEY = os.getenv("API_KEY")

CORS(app)
@app.route("/")
def home():
    return app.send_static_file("index.html")

@app.route("/weather")
def get_weather():
    if not API_KEY:
        return jsonify({"error": "API key fehlt"}),500
    city = request.args.get("city")

    if not city:
        return jsonify({
            "error": "Keine Stadt angegeben"
        }), 400
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=de"
    try:
        response = requests.get(url)
        data = response.json()
    except requests.exceptions.RequestException:
        return jsonify({"error": "API nicht erreichbar"}),500
    if data.get("cod") !=200:
        return jsonify({
            "error": "Stadt nicht gefunden"
        }),404
    return jsonify({
        "city": data["name"],
        "temperature": f"{round(data['main']['temp'])}°C",
        "description": data["weather"][0]["description"]
    })
if __name__== "__main__":
    
    app.run(host="0.0.0.0", port=5000)
    