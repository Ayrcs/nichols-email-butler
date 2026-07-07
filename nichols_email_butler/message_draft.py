from typing import Optional

from nichols_email_butler.sender_persona import SenderPersona


class MessageDraft:
    def __init__(self, persona: SenderPersona, subject: Optional[str] = None, text_body: Optional[str] = None, html_body: Optional[str] = None, sender: Optional[str] = None, recipient: Optional[str] = None):
        self.persona = persona
        self.subject = subject
        self.text_body = text_body
        self.html_body = html_body
        self.sender = sender
        self.recipient = recipient
