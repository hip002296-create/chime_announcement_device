import json, threading, time, queue, subprocess
from datetime import datetime
from pathlib import Path
from device.audio import play_mp3

class Scheduler:
    def __init__(self, data_dir, audio_dir, state, logs):
        self.path = Path(data_dir) / "reservations.json"
        self.audio_dir, self.state, self.logs = Path(audio_dir), state, logs
        self.queue = queue.Queue()
        self.stop_event = threading.Event()
        self.last_fired = set()
        self.thread = None
        self.worker = None

    def load(self):
        if not self.path.exists(): return []
        try: return json.loads(self.path.read_text(encoding="utf-8"))
        except Exception as e:
            self.logs.add("reservation", f"予約データ読込失敗: {e}")
            return []

    def save(self, items):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)

    def matches(self, r, now):
        if not r.get("enabled", True) or r.get("time") != now.strftime("%H:%M:%S"): return False
        repeat = r.get("repeat", "daily")
        today = now.date().isoformat()
        if repeat == "once": return r.get("date") == today
        start, end = r.get("start_date"), r.get("end_date")
        if start and today < start or end and today > end: return False
        if repeat == "daily": return True
        if repeat == "weekday": return now.weekday() < 5
        if repeat == "weekly": return now.weekday() in r.get("weekdays", [])
        return False

    def start(self):
        if self.thread: return
        self.worker = threading.Thread(target=self._worker, daemon=True)
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.worker.start(); self.thread.start()

    def _run(self):
        while not self.stop_event.is_set():
            now = datetime.now().astimezone()
            if self.state.time_synced:
                due = [r for r in self.load() if self.matches(r, now)]
                for r in sorted(due, key=lambda x: int(x["id"])):
                    key = (r["id"], now.date().isoformat())
                    if key not in self.last_fired:
                        self.last_fired.add(key); self.queue.put(r)
            time.sleep(max(0.05, 1 - datetime.now().microsecond / 1_000_000))

    def _worker(self):
        while not self.stop_event.is_set():
            try: r = self.queue.get(timeout=.5)
            except queue.Empty: continue
            try:
                master = self.state.master_volume
                effective = master * int(r.get("volume",100)) // 100
                play_mp3(self.audio_dir / r["audio"], effective)
                self.state.last_played = r.get("name","")
                self.state.last_played_at = datetime.now().astimezone().isoformat(timespec="seconds")
                self.logs.add("playback", f"予約再生: {r.get('name')}")
            except Exception as e:
                self.state.play_failures += 1
                self.logs.add("playback", f"再生失敗: {e}")
            finally: self.queue.task_done()
