from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.placeholder import show_placeholder


class ChartOfAccountsPage(QWidget):
    """Placeholder for chart of accounts."""

    def __init__(self) -> None:
        super().__init__()
        show_placeholder(self, "Chart of accounts")
