from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.placeholder import show_placeholder


class BookkeepingPage(QWidget):
    """Placeholder for bookkeeping."""

    def __init__(self) -> None:
        super().__init__()
        show_placeholder(self, "Bookkeeping")
