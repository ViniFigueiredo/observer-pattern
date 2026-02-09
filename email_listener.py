from event_listener import EventListener

class EmailAlertsListener(EventListener):
    def __init__(self, email: str, message: str):
        self.email = email
        self.message = message

    def update(self, filename: str):
        print(
            f"[EMAIL para {self.email}] "
            + self.message.replace("%s", filename)
        )
