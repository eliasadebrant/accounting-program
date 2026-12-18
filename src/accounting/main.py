import sqlite3
import sys
from contextlib import closing
from importlib.resources import files
from pathlib import Path

from PySide6.QtCore import QStandardPaths
from PySide6.QtWidgets import QApplication, QMessageBox

from accounting.database.connection import connect, initialize
from accounting.database.users import UserRepository
from accounting.gui.window import MainWindow
from accounting.services.auth import AuthenticationService


def main() -> int:
    """Launch the desktop application with a per-user database."""
    app = QApplication(sys.argv)
    app.setApplicationName("AccountingProgram")
    directory = QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.AppLocalDataLocation
    )
    if not directory:
        QMessageBox.critical(None, "Startup error", "No data directory.")
        return 1
    try:
        style = files("accounting.resources").joinpath("style.qss")
        app.setStyleSheet(style.read_text(encoding="utf-8"))
        with closing(connect(Path(directory) / "accounting.sqlite3")) as db:
            initialize(db)
            window = MainWindow(AuthenticationService(UserRepository(db)), 
                                dev_mode="--dev" in sys.argv)
            window.show()
            return app.exec()
    except (OSError, sqlite3.Error) as error:
        QMessageBox.critical(None, "Startup error", str(error))
        return 1


if __name__ == "__main__":
    sys.exit(main())
