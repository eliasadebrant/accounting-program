from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget,
)


class AccountForm(QFrame):
    """Shared account fields and actions for both entry pages."""

    def __init__(self, title: str, action: str, link: str) -> None:
        super().__init__()
        self.setObjectName("card")
        self.setFixedWidth(390)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(12)
        heading = QLabel(title)
        heading.setObjectName("heading")
        layout.addWidget(heading)
        self.fields = QVBoxLayout()
        layout.addLayout(self.fields)
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.submit = QPushButton(action)
        self.switch = QPushButton(link)
        self.switch.setObjectName("link")
        self.message = QLabel()
        self.message.setWordWrap(True)
        self.message.setTextFormat(Qt.TextFormat.PlainText)
        layout.addWidget(self.message)
        layout.addWidget(self.submit)
        layout.addWidget(self.switch)
        self.password.returnPressed.connect(self.submit.click)

    def mount(self, page: QWidget, name: QLineEdit | None = None) -> None:
        """Place the fields in tab order and center the form on its page."""
        if name is not None:
            self.fields.addWidget(QLabel("Full name"))
            self.fields.addWidget(name)
        self.fields.addWidget(QLabel("Username"))
        self.fields.addWidget(self.username)
        self.fields.addWidget(QLabel("Password"))
        self.fields.addWidget(self.password)
        layout = QVBoxLayout(page)
        layout.addWidget(self, alignment=Qt.AlignmentFlag.AlignCenter)

    def clear(self) -> None:
        for field in self.findChildren(QLineEdit):
            field.clear()
        self.message.clear()
