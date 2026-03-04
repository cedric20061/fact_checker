import os
from dotenv import load_dotenv
from services.claim_detector import ClaimDetector
from services.fact_checker import FactChecker

# Charger les variables d'environnement depuis .env
load_dotenv()

# Récupérer la clé API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY non trouvée dans .env")

# Initialiser les services
detector = ClaimDetector(api_key=api_key)
fact_checker = FactChecker(api_key=api_key)

# Tester
print("=== Claim Detection ===")
print(detector.detect("Paris is the capital of France"))

print("\n=== Fact Checking ===")
print(fact_checker.check_fact("Les APL seront abandonné pour les étudiants étrangés en juillet 2026"))