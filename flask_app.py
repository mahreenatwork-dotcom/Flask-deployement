from flask import Flask
from flask import request
from flask import render_template
import datetime
import requests
from geopy.geocoders import Nominatim
import folium

microweb_app = Flask(__name__)

WEATHER_CODES = {
    0: "Helder",
    1: "Overwegend helder",
    2: "Half bewolkt",
    3: "Bewolkt",
    45: "Mist",
    48: "Rijpmist",
    51: "Lichte motregen",
    53: "Motregen",
    55: "Zware motregen",
    61: "Lichte regen",
    63: "Regen",
    65: "Zware regen",
    71: "Lichte sneeuw",
    73: "Sneeuw",
    75: "Zware sneeuw",
    80: "Regenbuien",
    81: "Regenbuien",
    82: "Zware regenbuien",
    95: "Onweer"
}

@microweb_app.route("/")
def main():
    return render_template(
        "index.html",
        datetime_now=datetime.datetime.now()
    )

@microweb_app.route("/location")
def location():

    # Locatie bepalen via IP
    ip_data = requests.get(
        "http://ip-api.com/json/",
        timeout=10
    ).json()

    default_city = (
        ip_data.get("city", "") +
        ", " +
        ip_data.get("country", "")
    )

    city_country = request.args.get(
        "city",
        default_city
    )

    geolocator = Nominatim(
        user_agent="microweb_app"
    )

    loc = geolocator.geocode(
        city_country
    )

    if loc is None:
        return (
            "Locatie niet gevonden: "
            + city_country,
            404
        )

    coordinates = [
        loc.latitude,
        loc.longitude
    ]

    # Weer ophalen
    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": loc.latitude,
            "longitude": loc.longitude,
            "current_weather": "true"
        },
        timeout=10
    ).json()["current_weather"]

    description = WEATHER_CODES.get(
        weather["weathercode"],
        "Onbekend"
    )

    # Kaart maken
    m = folium.Map(
        location=coordinates,
        tiles="OpenStreetMap",
        zoom_start=12,
        height="80%"
    )

    folium.Marker(
        coordinates,
        popup=loc.address
    ).add_to(m)

    # Weer onderaan tonen
    weather_html = f"""
    <div style="
        position:fixed;
        bottom:0;
        left:0;
        width:100%;
        height:20%;
        background:white;
        font-family:sans-serif;
        padding:10px;
        box-sizing:border-box;
        z-index:9999;
        border-top:1px solid #cccccc;
    ">
        <h3>Weer in {city_country}</h3>
        <p>
            {description},
            {weather['temperature']} °C,
            wind {weather['windspeed']} km/u
        </p>
    </div>
    """

    html = m.get_root().render()

    return html.replace(
        "</body>",
        weather_html + "</body>"
    )

if __name__ == "__main__":
    microweb_app.run(
        host="0.0.0.0",
        port=5555
    )
    