from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then

scenarios("features/local.feature")


@given("I open the BrowserStack Local test page")
def open_local_page(page):
    # Only the title matters here, so don't wait for the page's fonts and scripts to load.
    page.goto("http://bs-local.com:45454", wait_until="commit")


@then(parsers.parse('the page title is "{title}"'))
def page_title_is(page, title):
    expect(page).to_have_title(title)
