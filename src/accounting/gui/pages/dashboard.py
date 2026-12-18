from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QListWidget, QVBoxLayout, QWidget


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
        layout.addWidget(QLabel("Your recent activity"))
        self.history = QListWidget()
        layout.addWidget(self.history)
        layout.addStretch()

    def show_history(self, entries) -> None:
        """Display user activity with local date and time."""
        self.history.clear()
        for entry in entries:
            stamp = entry.occurred_at.astimezone().strftime("%Y-%m-%d %H:%M")
            self.history.addItem(f"{stamp}  ·  {entry.action}")

