from email.utils import make_msgid, formatdate
from typing import Optional, List, Sequence
from email.message import EmailMessage

from nichols_email_butler.persona import Persona


class MessageDraft:
    def __init__(
        self,
        sender: Persona,
        recipient: Persona,
        cc_recipients: List[Persona] = [],
        subject: Optional[str] = None,
        text_body: Optional[str] = None,
        html_body: Optional[str] = None,
    ):
        self.sender = sender
        self.sender_domain = sender.email.split("@")[-1]
        self.recipient = recipient
        self.cc_recipients = cc_recipients

        self.subject = subject
        self.text_body = text_body
        self.html_body = html_body

        self._msg = self.create()

    def __get__(self, instance, owner) -> EmailMessage:
        if self._msg:
            return self._msg
        else:
            raise ValueError("Le mail n'est pas encore créé")

    def create(self) -> EmailMessage:
        msg = EmailMessage()
        msg["From"] = self.sender.email
        msg["To"] = self.recipient.email
        if self.cc_recipients:
            msg["Cc"] = ", ".join(recipient.email for recipient in self.cc_recipients)
        msg["Subject"] = self.subject
        msg["Date"] = formatdate(localtime=True)
        msg["Message-ID"] = make_msgid(domain=self.sender_domain)
        msg.set_content(self.text_body)
        msg.add_alternative(self.html_body, subtype="html")
        return msg

    @property
    def mime(self) -> EmailMessage:
        return self._msg

    @property
    def recipients_emails(self) -> list[str]:
        return [self.recipient.email] + [ccs.email for ccs in self.cc_recipients]