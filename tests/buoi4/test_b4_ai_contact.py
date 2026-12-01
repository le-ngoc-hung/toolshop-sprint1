from playwright.sync_api import expect

from pages.contact_page import ContactPage


def test_contact_missing_subject_shows_error(page):
    contact = ContactPage(page)
    contact.open()
    page.locator("#first_name").fill("Hung")
    page.locator("#last_name").fill("Le")
    page.locator("#email").fill("hung@example.com")
    page.locator("#message").fill("This is a test message for checking subject validation on the contact form.")
    contact.submit()
    page.wait_for_timeout(1000)
    expect(contact.errors).to_be_visible()