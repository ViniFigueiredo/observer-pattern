from event_manager import EventManager
class Editor:
    def __init__(self):
        self.events = EventManager()
        self.file = None

    def open_file(self, path: str) -> None:
        self.file = open(path, "a+")
        self.events.notify("open", path)

    def save_file(self) -> None:
        if self.file:
            self.file.flush()
            self.events.notify("save", self.file.name)
