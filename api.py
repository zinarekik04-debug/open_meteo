"""Accès à l'API Open-Meteo (gratuite, sans clé)."""
import requests

URL_VILLE = "https://geocoding-api.open-meteo.com/v1/search"
URL_METEO = "https://api.open-meteo.com/v1/forecast"


def _get(url, params):
    """Envoie une requête et renvoie le JSON, ou None en cas d'erreur."""
    try:
        reponse = requests.get(url, params=params, timeout=10)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.RequestException:
        print("Erreur : réseau ou serveur indisponible.")
    except ValueError:
        print("Erreur : réponse illisible.")
    return None


def chercher_meteo(nom):
    """Renvoie la météo actuelle d'une ville sous forme de dictionnaire."""
    donnees = _get(URL_VILLE, {"name": nom, "count": 1, "language": "fr"})
    if donnees is None:
        return None
    if not donnees.get("results"):
        print("Ville introuvable.")
        return None
    ville = donnees["results"][0]

    meteo = _get(URL_METEO, {
        "latitude": ville["latitude"],
        "longitude": ville["longitude"],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto",
    })
    if meteo is None or "current" not in meteo:
        return None
    actuel = meteo["current"]
    return {
        "ville": ville["name"],
        "pays": ville.get("country", "?"),
        "temperature": actuel["temperature_2m"],
        "humidite": actuel["relative_humidity_2m"],
        "vent": actuel["wind_speed_10m"],
        "date": actuel["time"],
    }
