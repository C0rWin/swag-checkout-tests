from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import data


class TestCheckout:
    cart_items = []

    def test_full_checkout_flow(self, page):
        lp = LoginPage(page)
        lp.open()
        lp.login(data.USER, data.PASSWORD)

        inv = InventoryPage(page)
        item = 'Sauce Labs Fleece Jacket'
        inv.add_to_cart_by_name(item)
        TestCheckout.cart_items.append(item)

        print('badge:', inv.cart_badge_count())   # debug

        cart = CartPage(page)
        cart.open()

        print('cart names:', cart.item_names())   # debug

        page.locator('[data-test="checkout"]').click()
        co = CheckoutPage(page)
        co.fill_info('jane', 'doe', '10001')
        co.finish()

        assert 'Thank you' in co.confirmation_text()
        assert len(TestCheckout.cart_items) == 1
