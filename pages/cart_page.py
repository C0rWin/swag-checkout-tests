class CartPage:
    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()

    def item_names(self):
        loc = self.page.locator('[data-test="inventory-item-name"]')
        return [loc.nth(i).text_content() for i in range(loc.count())]

    def remove_button_for(self, name):
        # was "remove_botton_for" — fixed typo
        slug = name.lower().replace(' ', '-')
        return self.page.locator(f'[data-test="remove-{slug}"]')
