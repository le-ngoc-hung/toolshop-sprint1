"""Buoi 4 - Tightened assertions: green on PROD, red on BUGGY."""
import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import money
from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.ui
def test_b4_a_add_to_cart_shows_a_toast(page):
    """Goal: user gets accurate feedback after add-to-cart."""
    product = HomePage(page).open().open_product("Combination Pliers").add_to_cart()
    expect(product.toast.first).to_have_text("Product added to shopping cart.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_b_cart_has_a_total(page):
    """Goal: cart shows accurate line price and total for quantity 2."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit_price_locator = page.get_by_test_id("unit-price")
    expect(unit_price_locator).to_be_visible()
    unit_price = money(unit_price_locator.inner_text())

    cart = product.add_to_cart(quantity=2).go_to_cart()
    expect(cart.product_titles.first).to_have_text("Combination Pliers")
    expect(cart.line_prices.first).to_be_visible()

    expected_total = round(unit_price * 2, 2)
    assert cart.line_totals() == [expected_total], (
        f"Expected line totals [{expected_total}], got {cart.line_totals()}"
    )
    assert cart.total_value() == expected_total, (
        f"Expected cart total {expected_total}, got {cart.total_value()}"
    )


@pytest.mark.regression
@pytest.mark.ui
def test_b4_c_search_without_results_counts_zero(page):
    """Goal: empty search state informs the user why the grid is empty."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.search_result_count).to_contain_text("0")
    expect(home.no_results).to_be_visible()
    expect(home.no_results).to_have_text("There are no products found.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_d_login_empty_form_stays_on_login(page):
    """Goal: validation messages are shown when submitting an empty login form."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(page).to_have_url(re.compile(r"/auth/login$"))
    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_e_header_has_contact_and_search(page):
    """Goal: header navigation and search controls have exact expected labels."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_f_home_lists_products(page, api):
    """Goal: catalogue is browsable across pages when total exceeds per_page."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    meta = api.get("/products", params={"page": 1}).json()
    if meta["total"] > meta["per_page"]:
        expect(home.pagination_next).to_be_visible()


@pytest.mark.regression
@pytest.mark.api
def test_b4_g_search_api_finds_wrench(api):
    """Goal: every product returned by searching 'wrench' must actually be a wrench."""
    names = [p["name"] for p in api.get("/products/search", params={"q": "wrench"}).json()["data"]]
    assert names, "Expected at least one product for query 'wrench'"
    non_wrenches = [n for n in names if "wrench" not in n.lower()]
    assert not non_wrenches, f"Non-wrench products returned for 'wrench': {non_wrenches}"