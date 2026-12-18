import sys
from PySide6.QtWidgets import QApplication, QMainWindow

def run_window(user):
    print("running the program...")
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
    return


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Accounting Program")
        self.resize(1200, 800)