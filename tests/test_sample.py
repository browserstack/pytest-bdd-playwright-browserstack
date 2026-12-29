from pytest_bdd import given, scenarios, then, when

scenarios("features/sample.feature")

FIRST_PRODUCT = "[id='1']"


@given("I am on the BrowserStack demo store")
def open_store(page):
    page.goto("https://bstackdemo.com/")


@when("I add the first product to the cart", target_fixture="product_name")
def add_first_product(page):
    product_name = page.locator(f"{FIRST_PRODUCT} .shelf-item__title").inner_text()
    page.locator(FIRST_PRODUCT).get_by_text("Add to cart").click()
    page.locator(".float-cart__content").wait_for()
    return product_name


@then("the cart shows the product I added")
def cart_has_product(page, product_name):
    cart_product = page.locator(".float-cart__content .shelf-item__details .title").first.inner_text()
    assert cart_product == product_name
