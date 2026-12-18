from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


def show_placeholder(page: QWidget, title: str) -> None:
    """Identify a section that has no operations yet."""
    layout = QVBoxLayout(page)
    heading = QLabel(title)
    heading.setObjectName("heading")
    layout.addWidget(heading)
    layout.addWidget(QLabel("This section is not available yet."))
    layout.addStretch()
