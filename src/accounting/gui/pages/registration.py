from PySide6.QtWidgets import QLineEdit, QWidget

from accounting.gui.widgets.account_form import AccountForm


class RegistrationPage(QWidget):
    """Collect new account details."""

    def __init__(self) -> None:
        super().__init__()
        self.name = QLineEdit()
        self.form = AccountForm("Create account", "Register", "Back to login")
        self.form.mount(self, self.name)
