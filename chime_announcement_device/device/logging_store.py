from collections import deque
from datetime import datetime
from threading import Lock

class LogStore:
    def __init__(self, limit=500):
        self._items = deque(maxlen=limit)
        self._lock = Lock()

    def add(self, category, message):
        item = {"time": datetime.now().astimezone().isoformat(timespec="seconds"),
                "category": category, "message": str(message)}
        with self._lock:
            self._items.appendleft(item)
        return item

    def all(self):
        with self._lock:
            return list(self._items)

    def clear(self):
        with self._lock:
            self._items.clear()
            self._items.appendleft({"time": datetime.now().astimezone().isoformat(timespec="seconds"),
                                    "category": "system", "message": "ログを消去しました"})
