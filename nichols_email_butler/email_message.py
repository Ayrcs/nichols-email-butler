from sender_profile import SenderProfile


class EmailMessage:
    def __init__(self, profile: SenderProfile):
        self.profile = profile
        self._message = None
        self._subject = None