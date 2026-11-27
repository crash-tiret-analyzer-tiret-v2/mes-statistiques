import csv
from pathlib import Path

fichier = Path("historique.csv")

print("\n================================")
print("     CRASH ANALYZER PRO")
print("       TABLEAU DE BORD")
print("================================")

if not fichier.exists():
    print("Aucun historique.")
    raise SystemExit

with fichier.open(encoding="utf-8") as f:
    lignes = list(csv.DictReader(f))

verifies = sum(x.get("Statut") == "VERIFIE" for x in lignes)
non_verifies = sum(x.get("Statut") == "NON VERIFIE" for x in lignes)

valeurs = []
for x in lignes:
    try:
        valeurs.append(float(x["Multiplicateur"]))
    except (ValueError, KeyError):
        pass

print("Vérifications :", len(lignes))
print("Réussies :", verifies)
print("Échouées :", non_verifies)
print("Multiplicateurs :", len(valeurs))

if valeurs:
    print("Moyenne :", round(sum(valeurs)/len(valeurs), 2), "x")
    print("Minimum :", min(valeurs), "x")
    print("Maximum :", max(valeurs), "x")

print("\nDonnées historiques uniquement.")
