from PySide6.QtWidgets import QApplication

from accounting.gui.window import MainWindow


def test_account_and_navigation_flow(auth, monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    app = QApplication.instance() or QApplication([])
    window = MainWindow(auth)
    window.show()
    app.processEvents()
    login = window.login.form
    registration = window.registration.form
    workspace = window.workspace
    assert login.isVisible()
    login.switch.click()
    assert registration.isVisible()
    window.registration.name.setText("Åsa")
    registration.username.setText("asa")
    registration.password.setText("secret")
    registration.submit.click()
    assert login.isVisible()
    assert not registration.password.text()
    assert login.username.text() == "asa"
    login.password.setText("wrong")
    login.submit.click()
    assert login.isVisible() and not login.password.text()
    login.password.setText("secret")
    login.submit.click()
    assert workspace.isVisible()
    assert "Åsa" in workspace.dashboard.welcome.text()
    assert workspace.pages.count() == 7
    for index in range(7):
        workspace.navigation.button(index).click()
        assert workspace.pages.currentIndex() == index
        assert workspace.logout.isVisible()
    workspace.logout.click()
    assert auth.current_user is None
    assert login.isVisible()
    assert not login.password.text() and not login.username.text()
    assert not workspace.dashboard.welcome.text()
    window.close()
