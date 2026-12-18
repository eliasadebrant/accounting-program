from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.placeholder import show_placeholder


class GeneralLedgerPage(QWidget):
    """Placeholder for general ledger."""

    def __init__(self) -> None:
        super().__init__()
        show_placeholder(self, "General ledger")
