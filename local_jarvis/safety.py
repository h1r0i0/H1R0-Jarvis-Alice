"""Authorization primitive; does not execute desktop commands."""
from threading import Lock

class ActionGate:
    def __init__(self):
        self._lock = Lock()
        self._stopped = False
        self._gaming = False

    def stop(self):
        with self._lock:
            self._stopped = True

    def gaming(self, enabled):
        with self._lock:
            self._gaming = bool(enabled)

    def allowed(self, action, confirmed=False):
        with self._lock:
            return (not self._stopped and not self._gaming
                    and action in {"read_screen", "open_app"}
                    and confirmed is True)
