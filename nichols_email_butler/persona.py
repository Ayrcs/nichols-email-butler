from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class Persona:
    """Professional persona used to draft emails in a consistent voice."""

    # Identity décrit la personne elle-même : nom, email, prénom, nom, téléphone, langue, localisation, etc.
    name: str | None = None
    email: str | None = None
    tone: str | None = None
    firstname: str | None = None
    lastname: str | None = None
    preferred_name: str | None = None
    pronouns: str | None = None
    phone: str | None = None
    age: int | None = None
    location: str | None = None
    timezone: str | None = None
    languages: list[str] = field(default_factory=list)
    default_language: str = "fr"

    # Professional profile décrit son contexte pro : poste, entreprise, département, industrie, responsabilités, expertise, projets, objectifs, contraintes.
    job_title: str | None = None
    company: str | None = None
    department: str | None = None
    industry: str | None = None
    seniority: str | None = None
    role_summary: str | None = None
    responsibilities: list[str] = field(default_factory=list)
    areas_of_expertise: list[str] = field(default_factory=list)
    current_projects: list[str] = field(default_factory=list)
    professional_goals: list[str] = field(default_factory=list)
    decision_authority: str | None = None
    constraints: list[str] = field(default_factory=list)

    # Relationship context décrit la relation avec le destinataire : contexte connu, historique partagé, attentes.
    relationship_to_contact: str | None = None
    known_context: str | None = None
    shared_history: list[str] = field(default_factory=list)
    stakeholder_expectations: list[str] = field(default_factory=list)

    # Communication style décrit comment elle écrit : ton, formalisme, chaleur, niveau de détail, vocabulaire, phrases préférées/évitées, formule de salutation, signature.
    formality: str | None = None
    directness: str | None = None
    warmth: str | None = None
    detail_level: str | None = None
    writing_style: str | None = None
    vocabulary: list[str] = field(default_factory=list)
    preferred_phrases: list[str] = field(default_factory=list)
    avoided_phrases: list[str] = field(default_factory=list)
    greeting_style: str | None = None
    closing_style: str | None = None
    signature: str | None = None
    emoji_policy: str | None = None
    punctuation_style: str | None = None
    humor_style: str | None = None

    # Email habits décrit ses habitudes spécifiques aux mails : style d’objet, intro, call-to-action, relance, refus, escalade, disponibilité.
    subject_style: str | None = None
    opening_style: str | None = None
    call_to_action_style: str | None = None
    follow_up_style: str | None = None
    meeting_request_style: str | None = None
    refusal_style: str | None = None
    escalation_style: str | None = None
    response_time_expectation: str | None = None
    preferred_channels: list[str] = field(default_factory=list)
    availability: str | None = None

    # Personalization and guardrails sert à cadrer ce que le LLM peut ou ne doit pas dire : détails personnels, priorités, sujets sensibles, règles de confidentialité, choses à ne jamais prétendre.
    personal_details: list[str] = field(default_factory=list)
    values: list[str] = field(default_factory=list)
    priorities: list[str] = field(default_factory=list)
    sensitive_topics: list[str] = field(default_factory=list)
    confidentiality_rules: list[str] = field(default_factory=list)
    never_claim: list[str] = field(default_factory=list)
    compliance_notes: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.name and not (self.firstname or self.lastname):
            self.firstname, self.lastname = self._split_name(self.name)

        if not self.name:
            self.name = self.full_name

        if not self.preferred_name:
            self.preferred_name = self.firstname or self.name

    @property
    def full_name(self) -> str | None:
        parts = [part for part in (self.firstname, self.lastname) if part]
        return " ".join(parts) or self.name

    @property
    def display_name(self) -> str | None:
        return self.preferred_name or self.full_name or self.email

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def update_from_dict(self, data: dict[str, Any]) -> None:
        for key, value in data.items():
            if hasattr(self, key):
                setattr(self, key, value)

        self.__post_init__()

    def professional_summary(self) -> str:
        parts = [
            self.full_name,
            self.job_title,
            self.department,
            self.company,
            self.industry,
        ]
        return " - ".join(str(part) for part in parts if part)

    def email_style_summary(self) -> str:
        details = {
            "tone": self.tone,
            "formality": self.formality,
            "directness": self.directness,
            "warmth": self.warmth,
            "detail_level": self.detail_level,
            "writing_style": self.writing_style,
            "greeting_style": self.greeting_style,
            "closing_style": self.closing_style,
        }
        return "\n".join(
            f"- {key}: {value}" for key, value in details.items() if value
        )

    def to_prompt_context(self) -> str:
        """Return compact instructions for an email generation prompt."""
        sections = [
            ("Identite", self.professional_summary()),
            ("Role", self.role_summary),
            ("Responsabilites", self._format_list(self.responsibilities)),
            ("Expertise", self._format_list(self.areas_of_expertise)),
            ("Projets actuels", self._format_list(self.current_projects)),
            ("Objectifs", self._format_list(self.professional_goals)),
            ("Contraintes", self._format_list(self.constraints)),
            ("Relation", self.relationship_to_contact),
            ("Contexte connu", self.known_context),
            ("Historique partage", self._format_list(self.shared_history)),
            ("Style email", self.email_style_summary()),
            ("Expressions a utiliser", self._format_list(self.preferred_phrases)),
            ("Expressions a eviter", self._format_list(self.avoided_phrases)),
            ("Appel a l'action", self.call_to_action_style),
            ("Relance", self.follow_up_style),
            ("Refus", self.refusal_style),
            ("Escalade", self.escalation_style),
            ("Signature", self.signature),
            ("Priorites", self._format_list(self.priorities)),
            ("Regles de confidentialite", self._format_list(self.confidentiality_rules)),
            ("Ne jamais pretendre", self._format_list(self.never_claim)),
            ("Notes conformite", self._format_list(self.compliance_notes)),
        ]

        return "\n\n".join(
            f"{title}:\n{content}" for title, content in sections if content
        )

    @staticmethod
    def _split_name(name: str) -> tuple[str | None, str | None]:
        parts = name.strip().split()
        if not parts:
            return None, None

        if len(parts) == 1:
            return parts[0], None

        return parts[0], " ".join(parts[1:])

    @staticmethod
    def _format_list(values: list[str]) -> str | None:
        if not values:
            return None

        return "\n".join(f"- {value}" for value in values)

    @classmethod
    def schema_for_llm(cls) -> str:
        return json.dumps(cls.__annotations__, indent=2, default=str)
