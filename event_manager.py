from collections import defaultdict
from typing import DefaultDict
from event_listener import EventListener

class EventManager:
    def __init__(self) -> None:
        # hashmap: tipo de evento -> lista de listeners
        self._listeners: DefaultDict[str, list[EventListener]] = defaultdict(list)

    def subscribe(self, event_type: str, listener: EventListener) -> None:
        self._listeners[event_type].append(listener)

    def unsubscribe(self, event_type: str, listener: EventListener) -> None:
        self._listeners[event_type].remove(listener)

    def notify(self, event_type: str, data: str) -> None:
        for listener in self._listeners[event_type]:
            listener.update(data)
