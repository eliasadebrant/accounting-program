from PySide6.QtWidgets import (
    QButtonGroup, QFrame, QHBoxLayout, QLabel, QPushButton, QStackedWidget,
    QVBoxLayout, QWidget,
)

from accounting.gui.pages.bookkeeping import BookkeepingPage
from accounting.gui.pages.chart_of_accounts import ChartOfAccountsPage
from accounting.gui.pages.dashboard import DashboardPage
from accounting.gui.pages.general_ledger import GeneralLedgerPage
from accounting.gui.pages.journal import JournalPage
from accounting.gui.pages.reports import ReportsPage
from accounting.gui.pages.settings import SettingsPage


class Workspace(QWidget):
    """Keep the navigation sidebar visible while changing sections."""

    def __init__(self) -> None:
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)
        menu = QVBoxLayout(sidebar)
        menu.addWidget(QLabel("ACCOUNTING"))
        self.navigation = QButtonGroup(self)
        self.pages = QStackedWidget()
        self.pages.setContentsMargins(28, 28, 28, 28)
        self.dashboard = DashboardPage()
        for title, page in (
            ("Dashboard", self.dashboard),
            ("Bookkeeping", BookkeepingPage()),
            ("Journal", JournalPage()),
            ("General ledger", GeneralLedgerPage()),
            ("Chart of accounts", ChartOfAccountsPage()),
            ("Reports", ReportsPage()),
            ("Settings", SettingsPage()),
        ):
            button = QPushButton(title)
            button.setCheckable(True)
            self.navigation.addButton(button, self.pages.addWidget(page))
            menu.addWidget(button)
        self.navigation.idClicked.connect(self.pages.setCurrentIndex)
        menu.addStretch()
        self.logout = QPushButton("Log out")
        menu.addWidget(self.logout)
        layout.addWidget(sidebar)
        layout.addWidget(self.pages)

    def show_dashboard(self, name: str) -> None:
        self.dashboard.welcome.setText(f"Welcome, {name}")
        self.pages.setCurrentWidget(self.dashboard)
        self.navigation.button(0).setChecked(True)
