from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.placeholder import show_placeholder


class ReportsPage(QWidget):
    """Placeholder for reports."""

    def __init__(self) -> None:
        super().__init__()
        show_placeholder(self, "Reports")
