from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
import os
import certifi 
import urllib3
from dotenv import load_dotenv


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
app = Flask(__name__)
API_KEY = os.getenv("API_KEY")

CORS(app)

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
        response = requests.get(url, verify= False)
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

    app.run(debug=True)
    