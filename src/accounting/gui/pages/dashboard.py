from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class DashboardPage(QWidget):
    """Welcome the signed-in user."""

    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        heading = QLabel("Dashboard")
        heading.setObjectName("heading")
        layout.addWidget(heading)
        self.welcome = QLabel()
        self.welcome.setTextFormat(Qt.TextFormat.PlainText)
        self.welcome.setWordWrap(True)
        layout.addWidget(self.welcome)
        layout.addWidget(QLabel("Accounting features are under development."))
        layout.addStretch()
