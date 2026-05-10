# Nama: Syazwani
# NIM: F1D02310140
# Kelas: D

import sys
from PySide6.QtWidgets import QApplication
from ui.mainwindow import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())