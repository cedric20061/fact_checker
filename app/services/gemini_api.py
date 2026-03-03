# gemini_api.py

import json
import re
import google.genai as genai


class OutputValidator:
    """Valide et nettoie les réponses JSON de l'API Gemini"""

    @staticmethod
    def clean_json_string(text: str) -> str:
        """Nettoie les réponses JSON encapsulées dans du markdown"""
        # Enlever les backticks markdown ```json ... ```
        if text.startswith("```"):
            # Chercher ```json ou juste ```
            match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', text)
            if match:
                return match.group(1).strip()
        return text.strip()

    @staticmethod
    def parse_json(text: str, fallback_data: dict = None) -> dict:
        """
        Essaie de parser du JSON, en nettoyant si nécessaire
        
        Args:
            text: Texte à parser
            fallback_data: Données par défaut si parsing échoue
            
        Returns:
            Dict parsé ou données par défaut
        """
        if fallback_data is None:
            fallback_data = {}

        try:
            # Essayer directement
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Nettoyer et réessayer
        cleaned_text = OutputValidator.clean_json_string(text)
        try:
            return json.loads(cleaned_text)
        except json.JSONDecodeError:
            pass

        # Si tout échoue, retourner les données par défaut
        return fallback_data

    @staticmethod
    def validate_claim_detector_output(data: dict) -> bool:
        """Valide la structure de la réponse ClaimDetector"""
        required_keys = ["is_claim", "confidence", "type"]
        if not all(k in data for k in required_keys):
            return False
        if not isinstance(data["confidence"], (int, float)) or not (0 <= data["confidence"] <= 1):
            return False
        return True

    @staticmethod
    def validate_fact_checker_output(data: dict) -> bool:
        """Valide la structure de la réponse FactChecker"""
        required_keys = ["claim", "verdict", "confidence", "reasoning"]
        if not all(k in data for k in required_keys):
            return False
        if not isinstance(data["confidence"], (int, float)) or not (0 <= data["confidence"] <= 1):
            return False
        valid_verdicts = ["true", "false", "uncertain"]
        if data.get("verdict") not in valid_verdicts:
            return False
        return True


class GeminiAPI:
    """Encapsule l'API Gemini pour centraliser la configuration et les appels"""

    def __init__(self, api_key: str, model: str = "gemini-3.5-flash"):
        """
        Initialise le client Gemini
        
        Args:
            api_key: Clé API Gemini
            model: Modèle à utiliser (par défaut gemini-3.5-flash)
        """
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate_content(self, prompt: str) -> str:
        """
        Génère du contenu via l'API Gemini
        
        Args:
            prompt: Le prompt à envoyer
            
        Returns:
            Texte de la réponse
        """
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        return response.text

    def generate_json(self, prompt: str, fallback_data: dict = None) -> dict:
        """
        Génère du contenu JSON via l'API Gemini
        
        Args:
            prompt: Le prompt à envoyer
            fallback_data: Données par défaut si parsing échoue
            
        Returns:
            Dict parsé
        """
        if fallback_data is None:
            fallback_data = {}

        response_text = self.generate_content(prompt)
        return OutputValidator.parse_json(response_text, fallback_data)
