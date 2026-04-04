class LoginPage:
    URL = 'https://www.saucedemo.com/'

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def login(self, user, password):
        self.page.locator('[data-test="username"]').fill(user)
        self.page.locator('[data-test="password"]').fill(password)
        self.page.locator('[data-test="login-button"]').click()

    def error_text(self):
        # error banner only appears after a failed submit
        return self.page.locator('[data-test="error"]').text_content()
