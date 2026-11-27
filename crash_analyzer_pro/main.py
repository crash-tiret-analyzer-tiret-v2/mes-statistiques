import hashlib
import csv
from datetime import datetime
from pathlib import Path

FICHIER = Path("historique.csv")

def verifier():
    print("\n===== CRASH ANALYZER PRO =====")
    seed = input("Seed : ").strip()
    multiplicateur = input("Multiplicateur observé (facultatif) : ").strip()

    if not seed:
        print("Seed obligatoire.")
        return

    empreinte = hashlib.sha256(seed.encode()).hexdigest()
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    nouveau = not FICHIER.exists()

    with FICHIER.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if nouveau:
            writer.writerow(["Date", "Seed", "Empreinte SHA-256",
                             "Empreinte calculée", "Multiplicateur", "Statut"])
        writer.writerow([date, seed, empreinte, empreinte,
                         multiplicateur, "Calcul effectué"])

    print("\nEmpreinte :", empreinte)
    print("Enregistrement réussi.")

verifier()
