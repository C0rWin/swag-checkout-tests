from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import data


def test_sort_low_to_high_then_add_cheapest(page):
    LoginPage(page).open()
    LoginPage(page).login(data.USER, data.PASSWORD)

    inv = InventoryPage(page)
    inv.sort_by('lohi')

    prices = inv.visible_prices()
    assert prices == sorted(prices)

    # add the third-cheapest item to cart
    # couldnt find a data-test for "nth item", using xpath
    page.locator('//div[contains(@class,"inventory_item")][3]//button').click()
    assert inv.cart_badge_count() == 1
