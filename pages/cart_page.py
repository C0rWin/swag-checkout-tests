class CartPage:
    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()

    def item_names(self):
        loc = self.page.locator('[data-test="inventory-item-name"]')
        return [loc.nth(i).text_content() for i in range(loc.count())]
