from datetime import datetime, timedelta
from threading import Lock

class DeviceState:
    def __init__(self):
        self.lock = Lock()
        self.last_sync = None
        self.ntp_server = ""
        self.wifi_connected = False
        self.last_played = ""
        self.last_played_at = ""
        self.play_failures = 0
        self.master_volume = 100

    @property
    def time_synced(self):
        return self.last_sync is not None and datetime.now().astimezone() - self.last_sync <= timedelta(hours=24)

    def snapshot(self):
        return {"time_synced":self.time_synced, "last_sync":self.last_sync,
                "ntp_server":self.ntp_server, "wifi_connected":self.wifi_connected,
                "last_played":self.last_played, "last_played_at":self.last_played_at,
                "play_failures":self.play_failures, "master_volume":self.master_volume}
