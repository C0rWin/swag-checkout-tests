class InventoryPage:
    def __init__(self, page):
        self.page = page

    def is_loaded(self):
        return self.page.locator('[data-test="inventory-container"]').is_visible()

    def items_count(self):
        return self.page.locator('[data-test="inventory-item"]').count()

    def add_to_cart_by_name(self, name):
        # data-test pattern: add-to-cart-<slugified-name>
        slug = name.lower().replace(' ', '-')
        self.page.locator(f'[data-test="add-to-cart-{slug}"]').click()

    def cart_badge_count(self):
        badge = self.page.locator('[data-test="shopping-cart-badge"]')
        if badge.count() == 0:
            return 0
        return int(badge.text_content())
