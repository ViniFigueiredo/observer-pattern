from event_listener import EventListener


class LoggingListener(EventListener):
    def __init__(self, log_filename: str, message: str):
        self.log_filename = log_filename
        self.message = message

    def update(self, filename: str):
        with open(self.log_filename, "a") as log:
            log.write(self.message.replace("%s", filename) + "\n")

