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
        - Retourne uniquement du JSON valide, sans Markdown, sans commentaire et sans texte autour.
        - Utilise uniquement les noms exacts des champs Python présents dans le schéma.
        - Tu dois créer une persona fictive complète, cohérente et réaliste à partir des informations fournies.
        - Tu dois inventer les champs manquants lorsque cela améliore la cohérence du personnage.
        - Les informations inventées doivent rester plausibles, sobres et proches de la réalité professionnelle du profil décrit.
        - Si une entreprise est mentionnée, utilise un domaine email plausible correspondant à cette entreprise, par exemple prenom.nom@samsung.com pour Samsung ou prenom.nom@backmarket.com pour Back Market.
        - Si un poste, une entreprise, un secteur ou un objectif est donné, déduis les responsabilités, priorités, contraintes, style de communication et attentes professionnelles cohérentes.
        - N'utilise null que si aucune valeur plausible ne peut être déduite ou inventée sans devenir incohérente.
        - N'écris jamais "None", "N/A" ou "unknown" sous forme de chaîne. Utilise null, une liste vide ou une valeur inventée plausible.
        - Garde un style réaliste : évite les détails trop romancés, les intitulés excessifs, les compétences invérifiables ou les informations sensibles inutiles.
        - Respecte les types attendus par le schéma : string, number, list ou null selon le champ.
        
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
