# fact_checker.py

from .gemini_api import GeminiAPI, OutputValidator


class FactChecker:
    """Vérifie les affirmations factuelles"""

    def __init__(self, api_key: str):
        """
        Initialise le vérificateur de faits
        
        Args:
            api_key: Clé API Gemini
        """
        self.gemini = GeminiAPI(api_key)
        
        self.system_prompt = """
            You are a professional fact-checking AI.

            Your task is to verify factual claims using general world knowledge and reasoning.

            You must:
            1. Evaluate whether the claim is true, false, or uncertain
            2. Provide a confidence score between 0 and 1
            3. Provide a short reasoning

            Rules:
            - Do not hallucinate fake sources
            - Be conservative when unsure
            - Prefer "uncertain" if not sure

            Return ONLY valid JSON:

            {
            "claim": string,
            "verdict": "true | false | uncertain",
            "confidence": number (0 to 1),
            "reasoning": string
            }
        """

    def check_fact(self, claim: str) -> dict:
        """
        Vérifie une affirmation factuelle
        
        Args:
            claim: L'affirmation à vérifier
            
        Returns:
            Dict avec verdict, confidence, reasoning et raw_output si erreur
        """
        prompt = f"""
            {self.system_prompt}

            CLAIM:
            \"\"\"{claim}\"\"\"
        """

        fallback_data = {
            "claim": claim,
            "verdict": "uncertain",
            "confidence": 0.0,
            "reasoning": "Failed to parse model output"
        }

        result = self.gemini.generate_json(prompt, fallback_data)

        # Valider la structure
        if not OutputValidator.validate_fact_checker_output(result):
            return {
                **fallback_data,
                "raw_output": str(result)
            }

        return result