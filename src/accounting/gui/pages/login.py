from PySide6.QtWidgets import QWidget

from accounting.gui.widgets.account_form import AccountForm


class LoginPage(QWidget):
    """Sign in with a local account."""

    def __init__(self) -> None:
        super().__init__()
        self.form = AccountForm("Welcome back", "Log in", "Create an account")
        self.form.mount(self)
