from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login('standard_user', 'secret_sauce')
    assert '/inventory.html' in page.url

    inv = InventoryPage(page)
    assert inv.is_loaded()
    assert inv.items_count() > 0


def test_invalid_password_shows_error(page):
    lp = LoginPage(page)
    lp.open()
    lp.login('standard_user', 'wrong_password')
    msg = lp.error_text()
    assert 'do not match' in msg
