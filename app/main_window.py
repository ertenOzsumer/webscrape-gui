# MainWindow — Defines the GUI layout and behavior.
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QGroupBox, QLineEdit, QComboBox, QPushButton, QProgressBar,
    QPlainTextEdit, QFileDialog, QTableWidget, QTableWidgetItem, QSpinBox
)
from PySide6.QtCore import Qt
from .worker import ScrapeWorker
from .models import ResultItem
from .utils import setup_logger, timestamp_filename
from .adapters.source_a import SourceAAdapter
from .adapters.source_b import SourceBAdapter
from .adapters.source_c import SourceCAdapter
import csv, os

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("WebScrape GUI")
        self.resize(1100, 720)

        # Optional: log file into current working dir
        self.logger = setup_logger()

        # Register sources here
        self.sources = {
            "Source A (demo)": SourceAAdapter(),
            "Source B (demo)": SourceBAdapter(),
            "Source C (demo)": SourceCAdapter(),
        }

        self._build_ui()

        self.worker = None
        self.results = []  # list[ResultItem]

    def _build_ui(self):
        root = QWidget()
        layout = QVBoxLayout(root)

        # Controls group
        controls = QGroupBox("Controls")
        grid = QGridLayout(controls)
        row = 0

        grid.addWidget(QLabel("Keyword"), row, 0)
        self.in_keyword = QLineEdit()
        self.in_keyword.setPlaceholderText("e.g., solar installers")
        grid.addWidget(self.in_keyword, row, 1)

        grid.addWidget(QLabel("Location"), row, 2)
        self.in_location = QLineEdit()
        self.in_location.setPlaceholderText("e.g., Amsterdam")
        grid.addWidget(self.in_location, row, 3)
        row += 1

        grid.addWidget(QLabel("Source"), row, 0)
        self.in_source = QComboBox()
        self.in_source.addItems(list(self.sources.keys()))
        grid.addWidget(self.in_source, row, 1)

        grid.addWidget(QLabel("Limit"), row, 2)
        self.in_limit = QSpinBox()
        self.in_limit.setRange(1, 100000)
        self.in_limit.setValue(250)
        grid.addWidget(self.in_limit, row, 3)
        row += 1

        self.btn_start = QPushButton("Start")
        self.btn_stop = QPushButton("Stop")
        self.btn_export = QPushButton("Export CSV")
        self.btn_export.setEnabled(False)

        grid.addWidget(self.btn_start, row, 0)
        grid.addWidget(self.btn_stop, row, 1)
        grid.addWidget(self.btn_export, row, 3)

        layout.addWidget(controls)

        # Progress + Logs
        meta = QGroupBox("Progress & Logs")
        v = QVBoxLayout(meta)
        self.progress = QProgressBar()
        self.progress.setValue(0)
        v.addWidget(self.progress)
        self.logs = QPlainTextEdit()
        self.logs.setReadOnly(True)
        v.addWidget(self.logs)
        layout.addWidget(meta)

        # Results table
        tbl_group = QGroupBox("Results")
        tv = QVBoxLayout(tbl_group)
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([
            "Source", "Name", "Website", "Email", "Phone", "Address", "Category"]
        )
        self.table.horizontalHeader().setStretchLastSection(True)
        tv.addWidget(self.table)
        layout.addWidget(tbl_group)

        # Wire up events
        self.btn_start.clicked.connect(self.on_start)
        self.btn_stop.clicked.connect(self.on_stop)
        self.btn_export.clicked.connect(self.on_export)

        self.setCentralWidget(root)

        # Load stylesheet
        try:
            with open(os.path.join(os.path.dirname(__file__), "..", "assets", "app.css"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception:
            pass

    def on_start(self):
        if self.worker and self.worker.isRunning():
            self._log("Worker already running.")
            return
        self.results.clear()
        self.table.setRowCount(0)
        self.progress.setValue(0)
        src_key = self.in_source.currentText()
        adapter = self.sources[src_key]
        params = dict(
            keyword=self.in_keyword.text().strip(),
            location=self.in_location.text().strip(),
        )
        limit = int(self.in_limit.value())
        self.worker = ScrapeWorker(adapter, params=params, limit=limit)
        self.worker.progress.connect(self.progress.setValue)
        self.worker.log.connect(self._log)
        self.worker.result.connect(self._add_result)
        self.worker.finished.connect(self._finished)
        self.btn_start.setEnabled(False)
        self.btn_export.setEnabled(False)
        self.worker.start()

    def on_stop(self):
        if self.worker and self.worker.isRunning():
            self.worker.stop()
            self._log("Stop requested…")

    def on_export(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save CSV", timestamp_filename("results", "csv"), "CSV (*.csv)")
        if not path:
            return
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["source","name","website","email","phone","address","category"])
            for r in self.results:
                w.writerow([r.source, r.name, r.website or "", r.email or "", r.phone or "", r.address or "", r.category or ""])
        self._log(f"Exported {len(self.results)} rows to {path}")

    def _log(self, msg: str):
        self.logs.appendPlainText(msg)

    def _add_result(self, item: dict):
        try:
            model = ResultItem(**item)
        except Exception as e:
            self._log(f"Invalid item skipped: {e}")
            return
        self.results.append(model)
        row = self.table.rowCount()
        self.table.insertRow(row)
        values = [model.source, model.name, model.website, model.email, model.phone, model.address, model.category]
        for col, val in enumerate(values):
            self.table.setItem(row, col, QTableWidgetItem(val or ""))

    def _finished(self, ok: bool, count: int):
        self._log(f"Finished. success={ok}, items={count}")
        self.btn_start.setEnabled(True)
        self.btn_export.setEnabled(bool(self.results))
