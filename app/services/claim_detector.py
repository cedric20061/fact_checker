# claim_detector.py

from .gemini_api import GeminiAPI, OutputValidator


class ClaimDetector:
    """Détecte si un texte contient une affirmation vérifiable"""

    def __init__(self, api_key: str):
        """
        Initialise le détecteur d'affirmations
        
        Args:
            api_key: Clé API Gemini
        """
        self.gemini = GeminiAPI(api_key)
        
        self.system_prompt = """
            You are a strict NLP classifier.

            Your task is to determine whether a text contains a factual claim that can be verified using external sources.

            A factual claim is:
            - A statement about the real world
            - Can be true or false
            - Can be verified

            Not factual claims include:
            - jokes
            - personal opinions
            - emotions
            - casual conversations
            - memes
            
            Do not explain.
            Do not include markdown.
            Return ONLY valid JSON with:
            {
            "is_claim": boolean,
            "confidence": number between 0 and 1,
            "type": "fact_claim | opinion | joke | personal | unclear"
            }
        """

    def detect(self, text: str) -> dict:
        """
        Détecte si le texte contient une affirmation vérifiable
        
        Args:
            text: Texte à analyser
            
        Returns:
            Dict avec is_claim, confidence, type et raw_output si erreur
        """
        prompt = f"""
            {self.system_prompt}

            TEXT:
            \"\"\"{text}\"\"\"
        """

        fallback_data = {
            "is_claim": False,
            "confidence": 0.0,
            "type": "unclear"
        }

        result = self.gemini.generate_json(prompt, fallback_data)

        # Valider la structure
        if not OutputValidator.validate_claim_detector_output(result):
            return {
                **fallback_data,
                "raw_output": str(result)
            }

        return result