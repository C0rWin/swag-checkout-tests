class InventoryPage:
    def __init__(self, page):
        self.page = page

    def is_loaded(self):
        return self.page.locator('[data-test="inventory-container"]').is_visible()

    def items_count(self):
        return self.page.locator('[data-test="inventory-item"]').count()

    def add_to_cart_by_name(self, name):
        slug = name.lower().replace(' ', '-')
        self.page.locator(f'[data-test="add-to-cart-{slug}"]').click()

    def cart_badge_count(self):
        badge = self.page.locator('[data-test="shopping-cart-badge"]')
        if badge.count() == 0:
            return 0
        return int(badge.text_content())

    def sort_by(self, value):
        self.page.locator('[data-test="product-sort-container"]').select_option(value)

    def visible_prices(self):
        loc = self.page.locator('[data-test="inventory-item-price"]')
        out = []
        for i in range(loc.count()):
            out.append(float(loc.nth(i).text_content().replace('$', '')))
        return out

    def logout(self):
        # TODO: this works locally 99% of the time, dunno why CI hates it
        self.page.locator('#react-burger-menu-btn').click()
        self.page.locator('#logout_sidebar_link').click()
