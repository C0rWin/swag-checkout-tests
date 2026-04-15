from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import data


def test_sort_low_to_high(page):
    LoginPage(page).open()
    LoginPage(page).login(data.USER, data.PASSWORD)

    inv = InventoryPage(page)
    inv.sort_by('lohi')

    prices = inv.visible_prices()
    assert prices == sorted(prices)
