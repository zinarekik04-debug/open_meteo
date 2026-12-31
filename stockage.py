"""Relit la collection au démarrage."""
import json

FICHIER = "data.json"


def charger():
    try:
        with open(FICHIER, encoding="utf-8") as f:
            donnees = json.load(f)
        if isinstance(donnees, list):
            return donnees
        print("Attention : format de data.json incorrect.")
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        print("Attention : data.json illisible.")
    return []


def sauvegarder(villes):
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(villes, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        print("Erreur : impossible d'écrire le fichier.")
        return False


def ajouter(releve, villes):
    """Ajoute la ville, ou met à jour sa météo si elle existe déjà."""
    for i, v in enumerate(villes):
        if (v["ville"], v["pays"]) == (releve["ville"], releve["pays"]):
            villes[i] = releve
            break
    else:
        villes.append(releve)
    return sauvegarder(villes)
