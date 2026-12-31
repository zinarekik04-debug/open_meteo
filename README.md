# Météo des villes

Cherche la météo actuelle d'une ville (API Open-Meteo, sans clé) et l'enregistre dans `data.json`.

## Lancer

    pip install -r requirements.txt
    python main.py

## Fichiers

- `api.py` : accès à l'API
- `stockage.py` : lecture et écriture de data.json
- `main.py` : menu (afficher, ajouter, rechercher, quitter)

## Erreurs gérées

Pas de réseau, ville introuvable, saisie invalide, fichier absent ou abîmé.

Displaying stockage.txt.
