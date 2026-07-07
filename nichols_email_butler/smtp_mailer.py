import smtplib

from config import Config
from message_draft import MessageDraft


class SmtpMailer:
    def __init__(self, config: Config):
        self._config = config

        # SMTP Server config
        self._smtp_host = config["smtp.server.host"]
        self._smtp_port = config["smtp.server.port"]
        self._username = config["smtp.server.username"]
        self._password = config["smtp.server.password"]

        # SMTP Headers config
        self._default_ehlo = config["smtp.default_headers.ehlo"]

    def send(self, message: MessageDraft):
        with smtplib.SMTP(self._smtp_host, self._smtp_port) as smtp:
            smtp.set_debuglevel(1)  # affiche le dialogue SMTP, comme swaks
            smtp.ehlo(message.sender_domain)  # personnalise le EHLO
            smtp.starttls()
            smtp.ehlo(message.sender_domain)
            smtp.login(self._username, self._password)
            smtp.send_message(
                message.mime,
                from_addr=message.sender.email,
                to_addrs=message.recipients_emails
            )