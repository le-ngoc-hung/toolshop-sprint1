# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `pytest tests/buoi4/test_b4_loose.py --screenshot only-on-failure`, 2026-12-01, branch `sprint3/buoi4-hoan-thien`

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Add to cart toast | Toast message text after adding product to cart does not match specification | Low | `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast` |
| BUG-002 | Shopping cart | Cart line total / grand total calculation is incorrect for quantity 2 | High | `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total` |
| BUG-003 | Product search | Empty search result does not display the expected no-results message | Medium | `tests/buoi4/test_b4_loose.py::test_b4_c_search_without_results_counts_zero` |
| BUG-004 | Login validation | Submitting an empty login form shows missing or incorrect validation errors | Medium | `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login` |
| BUG-005 | Catalogue pagination | Next-page pagination control is missing even when total products exceed per_page | High | `tests/buoi4/test_b4_loose.py::test_b4_f_home_lists_products` |

---

## BUG-001 - Toast message text after adding product to cart does not match specification

- **Feature:** Product Detail / Add to Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com`.
  2. Click on the product **Combination Pliers**.
  3. Click **Add to cart** and read the toast notification.
- **Expected:** Toast displays exact text `"Product added to shopping cart."`.
- **Actual:** Toast displays incorrect text on BUGGY *(điền nguyên văn dòng Actual value từ terminal BUGGY của bạn)*.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast`
- **Evidence:** `docs/screenshots/BUG-001.png`, trace in artifact `report-buggy`
- **Notes:** Green on PROD.

## BUG-002 - Cart line total / grand total calculation is incorrect for quantity 2

- **Feature:** Shopping Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com`.
  2. Open **Combination Pliers**, note the unit price.
  3. Set quantity to `2`, click **Add to cart**, then open the Cart page.
- **Expected:** Line total and cart total both equal `unit_price * 2`.
- **Actual:** Line total / cart total does not equal `unit_price * 2` *(điền đúng số thực tế từ terminal BUGGY)*.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Evidence:** `docs/screenshots/BUG-002.png`, trace in artifact `report-buggy`
- **Notes:** Green on PROD.

## BUG-003 - Empty search result does not display the expected no-results message

- **Feature:** Search
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com`.
  2. Enter `zzz-no-such-tool` into the search box and click **Search**.
  3. Observe the product grid area.
- **Expected:** Element `[data-test="no-results"]` is visible with text `"There are no products found."`.
- **Actual:** No-results message is missing or displays different text *(điền nguyên văn lỗi từ terminal BUGGY)*.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_c_search_without_results_counts_zero`
- **Evidence:** `docs/screenshots/BUG-003.png`, trace in artifact `report-buggy`
- **Notes:** Green on PROD.

## BUG-004 - Submitting an empty login form shows missing or incorrect validation errors

- **Feature:** Authentication / Login
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Leave both **Email** and **Password** empty.
  3. Click **Login**.
- **Expected:** `email-error` shows `"Email is required"` and `password-error` shows `"Password is required"`.
- **Actual:** Validation messages are missing or do not match expected wording *(điền nguyên văn lỗi từ terminal BUGGY)*.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace in artifact `report-buggy`
- **Notes:** Green on PROD.

## BUG-005 - Next-page pagination control is missing when total products exceed per_page

- **Feature:** Home / Product Catalogue Pagination
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com`.
  2. Check `GET /products?page=1` (`total > per_page`).
  3. Scroll to the bottom of the product grid to find the next-page button (`[data-test="pagination-next"]`).
- **Expected:** The pagination next button (`pagination-next`) is visible so users can browse all products.
- **Actual:** `[data-test="pagination-next"]` is not visible on the page.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_f_home_lists_products`
- **Evidence:** `docs/screenshots/BUG-005.png`, trace in artifact `report-buggy`
- **Notes:** Green on PROD; checked dynamically against API `total > per_page` rather than hard-coding product count.