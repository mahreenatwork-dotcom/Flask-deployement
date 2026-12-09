# Flask Deployment
 
Twee Flask-toepassingen voor een geautomatiseerde deployment op een CML Linux-server.
 
| Applicatie | Bestand | Poort | Beschrijving |
|---|---|---|---|
| flask_app | flask_app.py | 5555 | Webapp met kaart van de locatie (geopy, folium) |
| flask_app_login | flask_app_login.py | 5556 (HTTPS) | Login/signup met SQLite |
 
## Installatie (handmatig)
 
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python flask_app.py
    python flask_app_login.py
 
## Automatische deployment
 
Zie `prep.sh` en `deploy.sh` (komen in de volgende stappen).
