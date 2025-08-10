# __main__.py — Entry point
# Launches the PySide6 application.

from PySide6.QtWidgets import QApplication
from .main_window import MainWindow
import sys

def main():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
