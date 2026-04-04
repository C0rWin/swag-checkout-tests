from pages.login_page import LoginPage


def test_valid_login(page):
    lp = LoginPage(page)
    lp.open()
    lp.login('standard_user', 'secret_sauce')
    # if login worked we land on /inventory.html
    assert '/inventory.html' in page.url


def test_invalid_password_shows_error(page):
    lp = LoginPage(page)
    lp.open()
    lp.login('standard_user', 'wrong_password')
    msg = lp.error_text()
    assert 'do not match' in msg
