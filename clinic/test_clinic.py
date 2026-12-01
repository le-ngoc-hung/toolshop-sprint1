"""Flaky clinic (buoi 4, exercise B4.1). Five sick tests - cured without sleep."""
import pytest
from playwright.sync_api import expect

from conftest import new_email, register_user, strong_password
from pages.home_page import PRODUCT_LIST, HomePage


@pytest.fixture
def cart_id(api):
    """Each cart test gets its own isolated cart."""
    created_id = api.post("/carts").json()["id"]
    assert created_id
    return created_id


# Patient 1 - wait for search_completed before reading product names
def test_patient1_search_hammer(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.search("hammer")
    expect(home.search_completed).to_be_visible()
    names = home.product_names.all_inner_texts()
    assert names and all("hammer" in n.lower() for n in names), names


# Patient 2 - wait for sort network response and sorting_completed instead of sleep
def test_patient2_sort_price_desc(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    with page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None):
        home.sort_by("price,desc")
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=True), prices


# Patient 3 - independent cart creation via fixture (no shared global CART_ID)
def test_patient3_a_create_cart(cart_id):
    assert cart_id


def test_patient3_b_add_product_to_the_same_cart(api, cart_id):
    product = api.get("/products", params={"page": 1}).json()["data"][0]
    response = api.post(f"/carts/{cart_id}", data={"product_id": product["id"], "quantity": 1})
    assert response.ok, response.text()


# Patient 4 - unique email per run via new_email()
def test_patient4_register_clinic_user(api):
    response = register_user(api, new_email(), strong_password())
    assert response.status == 201, response.text()


# Patient 5 - press PageDown 4 times (20 per step) and wait for each response
def test_patient5_price_slider_max_20(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.price_slider_max.focus()
    last = None
    for _ in range(4):
        with page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None) as last:
            home.price_slider_max.press("PageDown")
    expected_names = [item["name"] for item in last.value.json()["data"]]
    expect(home.product_names).to_have_text(expected_names)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    prices = home.prices()
    assert prices and all(p <= 20 for p in prices), prices