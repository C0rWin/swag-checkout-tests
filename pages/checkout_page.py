class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def fill_info(self, first, last, postal):
        self.page.locator('[data-test="firstName"]').fill(first)
        self.page.locator('[data-test="lastName"]').fill(last)
        self.page.locator('[data-test="postalCode"]').fill(postal)
        self.page.locator('[data-test="continue"]').click()

    def finish(self):
        self.page.locator('[data-test="finish"]').click()

    def confirmation_text(self):
        return self.page.locator('[data-test="complete-header"]').text_content()
