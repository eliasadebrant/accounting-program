import sqlite3

from argon2.exceptions import Argon2Error, InvalidHashError
from PySide6.QtWidgets import QMainWindow, QStackedWidget

from accounting.gui.pages.login import LoginPage
from accounting.gui.pages.registration import RegistrationPage
from accounting.gui.workspace import Workspace
from accounting.services.auth import AuthenticationService


class MainWindow(QMainWindow):
    """Coordinate the account pages and authenticated workspace."""

    def __init__(self, auth: AuthenticationService, 
                    dev_mode: bool = True) -> None:
        super().__init__()
        self.auth = auth
        self.setWindowTitle("Accounting Software")
        self.resize(1100, 720)
        self.stack = QStackedWidget()
        
        self.setCentralWidget(self.stack)

        self.login = LoginPage()
        self.registration = RegistrationPage()
        self.workspace = Workspace()
        for page in (self.login, self.registration, self.workspace):
            self.stack.addWidget(page)
        self.login.form.submit.clicked.connect(self._login)
        self.login.form.switch.clicked.connect(self._show_registration)
        self.registration.form.submit.clicked.connect(self._register)
        self.registration.form.switch.clicked.connect(self._show_login)
        self.workspace.logout.clicked.connect(self._logout)
        self.login.form.username.setFocus()

        #Temporary for development
        if dev_mode:
            user = self.auth.login_developer()
            self.workspace.show_dashboard(user.name)
            self.stack.setCurrentWidget(self.workspace)


    def _show_registration(self) -> None:
        self.login.form.clear()
        self.stack.setCurrentWidget(self.registration)
        self.registration.name.setFocus()

    def _show_login(self) -> None:
        self.registration.form.clear()
        self.stack.setCurrentWidget(self.login)
        self.login.form.username.setFocus()

    def _register(self) -> None:
        form = self.registration.form
        try:
            user = self.auth.register(
                form.username.text(),
                self.registration.name.text(),
                form.password.text(),
            )
        except (sqlite3.Error, Argon2Error):
            form.message.setText("Could not save account. Try again.")
            return
        except ValueError as error:
            form.message.setText(str(error))
            return
        self._show_login()
        self.login.form.username.setText(user.username)
        self.login.form.message.setText("Account created. Log in to continue.")
        self.login.form.password.setFocus()

    def _login(self) -> None:
        form = self.login.form
        try:
            user = self.auth.login(form.username.text(), form.password.text())
        except (sqlite3.Error, Argon2Error, InvalidHashError):
            form.message.setText("Could not verify account. Try again.")
            return
        finally:
            form.password.clear()
        if user is None:
            form.message.setText("Incorrect username or password.")
            return
        form.clear()
        self.workspace.show_dashboard(user.name)
        self.workspace.dashboard.show_history(self.auth._users.history(user.id))
        self.stack.setCurrentWidget(self.workspace)

    def _logout(self) -> None:
        self.auth.logout()
        self.workspace.dashboard.welcome.clear()
        self._show_login()

    
