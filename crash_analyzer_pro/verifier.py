import hashlib
import csv
import re
from pathlib import Path
from datetime import datetime

FICHIER = Path("historique.csv")

print("\n===== CRASH ANALYZER PRO =====")
print("VERIFICATION CRYPTOGRAPHIQUE SHA-256\n")

seed = input("Seed révélé : ").strip()
engagement = re.sub(r"\s+", "", input("Engagement SHA-256 : ")).lower()
crash = input("Multiplicateur observé (facultatif) : ").strip()

if not seed or not re.fullmatch(r"[0-9a-f]{64}", engagement):
    print("Erreur : seed ou empreinte invalide.")
    raise SystemExit

calcule = hashlib.sha256(seed.encode()).hexdigest()
statut = "VERIFIE" if calcule == engagement else "NON VERIFIE"

print("\nEmpreinte calculée :", calcule)
print("Statut :", statut)

nouveau = not FICHIER.exists()

with FICHIER.open("a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if nouveau:
        writer.writerow(["Date", "Seed", "Engagement", "Empreinte calculee", "Multiplicateur", "Statut"])
    writer.writerow([datetime.now().isoformat(timespec="seconds"),
                     seed, engagement, calcule, crash, statut])

print("Historique enregistré.")
