import json

from nichols_email_butler.config import Config
from nichols_email_butler.llm_client import LLMClient
from persona import Persona


class PersonaBuilder:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def build_from_text(self, text: str) -> Persona:
        try:
            data = self._extract_persona_data(text)
            print(data)
            persona = Persona(**data)
            print(persona)
            return persona
        except Exception as e:
            raise e

    def _extract_persona_data(self, text: str) -> dict:
        prompt = f"""
        À partir du texte suivant, génère un JSON compatible avec la classe Persona.

        Règles :
        - retourne uniquement du JSON valide
        - utilise les noms exacts des champs Python
        - utilise null si une information est inconnue
        - n’invente pas d’informations absentes
        
        Schéma :
        {Persona.schema_for_llm()}

        Texte :
        {text}
        """

        response = self.llm_client.create(prompt)
        return json.loads(response)

llm_client = LLMClient(Config(path="../config.toml"))
persona = PersonaBuilder(llm_client=llm_client).build_from_text(text="""
Une femme de 40 ans qui est responsable sales des diagnostics de battery chez BackMarket. Elle cherche à toruver des partenaires pour améliorer les processus de controle de qualité des batteries. Elle souhaite contacter une personne experte en chimie des batteries, lui exposer ses besoins et obtenir des infos sur les services proposés qui pourraient l'aider.""")
