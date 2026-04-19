from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import data


def test_valid_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login(data.USER, data.PASSWORD)
    assert '/inventory.html' in page.url

    inv = InventoryPage(page)
    assert inv.is_loaded()
    assert inv.items_count() > 0


def test_invalid_password_shows_error(page):
    lp = LoginPage(page)
    lp.open()
    lp.login(data.USER, 'wrong_password')
    msg = lp.error_text()
    assert 'do not match' in msg


def test_logout_returns_to_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login(data.USER, data.PASSWORD)

    inv = InventoryPage(page)
    inv.logout()

    assert page.url.rstrip('/').endswith('saucedemo.com')
