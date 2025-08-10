# QThread worker that runs adapter.search() and emits progress/results.
from PySide6.QtCore import QThread, Signal
from typing import List, Dict, Any
import time, random

class ScrapeWorker(QThread):
    progress = Signal(int)          # emits 0..100
    log = Signal(str)               # log messages
    result = Signal(dict)           # single item dict
    finished = Signal(bool, int)    # finished(success, count)

    def __init__(self, adapter, params: Dict[str, Any], limit: int = 200, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.adapter = adapter
        self.params = params
        self.limit = limit
        self._stop = False

    def run(self):
        self.log.emit(f"Starting: {self.adapter.name}")
        count = 0
        try:
            for i, item in enumerate(self.adapter.search(**self.params)):
                if self._stop:
                    self.log.emit("Stop requested. Shutting down...")
                    break
                self.result.emit(item)
                count += 1
                if self.limit and count >= self.limit:
                    self.log.emit("Limit reached.")
                    break
                # basic progress tick (adapter may yield unknown total)
                prog = min(100, int((i + 1) % 100))
                self.progress.emit(prog)
        except Exception as e:
            self.log.emit(f"Error: {e}")
            self.finished.emit(False, count)
            return
        self.progress.emit(100)
        self.finished.emit(True, count)

    def stop(self):
        self._stop = True
        try:
            self.adapter.stop()
        except Exception:
            pass
