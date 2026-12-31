"""Programme principal : le menu."""
from api import chercher_meteo
from stockage import charger, ajouter


def formater(v):
    return (f"{v['ville']} ({v['pays']}) : {v['temperature']} °C - "
            f"humidité {v['humidite']} %, vent {v['vent']} km/h ({v['date']})")


def afficher(villes):
    if not villes:
        print("La collection est vide.")
    for numero, v in enumerate(villes, start=1):
        print(f"{numero}. {formater(v)}")


def ajouter_ville(villes):
    nom = input("Nom de la ville : ").strip()
    if len(nom) < 2:
        print("Saisie invalide.")
        return

    releve = chercher_meteo(nom)
    if releve is None:
        return

    print(formater(releve))
    if input("Enregistrer ? (o/n) : ").strip().lower() == "o":
        if ajouter(releve, villes):
            print("Ville enregistrée.")


def rechercher(villes):
    mot = input("Ville à rechercher : ").strip().casefold()
    if not mot:
        print("Saisie invalide.")
        return

    afficher([v for v in villes if mot in v["ville"].casefold()])


def menu():
    villes = charger()
    while True:
        print("\n1. Afficher  2. Ajouter  3. Rechercher  4. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher(villes)
        elif choix == "2":
            ajouter_ville(villes)
        elif choix == "3":
            rechercher(villes)
        elif choix == "4":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
