from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import data


def test_add_two_items_to_cart(page):
    LoginPage(page).open()
    LoginPage(page).login(data.USER, data.PASSWORD)

    inv = InventoryPage(page)
    for name in data.PRODUCTS:
        inv.add_to_cart_by_name(name)

    assert inv.cart_badge_count() == 2

    cart = CartPage(page)
    cart.open()
    names = cart.item_names()
    for p in data.PRODUCTS:
        assert p in names
