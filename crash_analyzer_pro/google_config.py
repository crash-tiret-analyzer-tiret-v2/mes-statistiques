import os

GOOGLE_WEBHOOK_URL = os.getenv("GOOGLE_WEBHOOK_URL", "")

def verifier_configuration():
    if not GOOGLE_WEBHOOK_URL:
        print("Google Sheets : connexion non configurée.")
        return False

    if not GOOGLE_WEBHOOK_URL.startswith("https://script.google.com/"):
        print("Adresse Google Apps Script invalide.")
        return False

    print("Google Sheets : configuration présente.")
    return True

if __name__ == "__main__":
    verifier_configuration()
