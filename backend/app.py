from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
import os
import certifi 
import urllib3
from dotenv import load_dotenv


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()
app = Flask(__name__)
API_KEY = os.getenv("6cf89c6f975d22f06533439bcf8be671")
CORS(app)

@app.route("/weather")
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({
            "error": "Keine Stadt angegeben"
        }), 400
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=de"
    response = requests.get(url, verify= False)
    data = response.json()
    if data.get("cod") !=200:
        return jsonify({
            "error": "Stadt nicht gefinden"
        }),404
    return jsonify({
        "city": data["name"],
        "temperature": f"{round(data['main']['temp'])}°C",
        "description": data["weather"][0]["description"]
    })
if __name__== "__main__":

    app.run(debug=True)
