from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.placeholder import show_placeholder


class JournalPage(QWidget):
    """Placeholder for journal."""

    def __init__(self) -> None:
        super().__init__()
        show_placeholder(self, "Journal")
