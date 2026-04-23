import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        yield b
        b.close()


@pytest.fixture(scope='session')
def context(browser):
    # session-scoped to avoid recreating context every test
    # FIXME: revisit, not sure this is right
    ctx = browser.new_context()
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    p = context.new_page()
    context.clear_cookies()
    print(p.url)   # debug — remove when stable
    yield p
    p.close()
