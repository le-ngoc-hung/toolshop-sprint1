import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.regression
@pytest.mark.ui
def test_b4_ai_contact_missing_subject_shows_error(page):
    contact = ContactPage(page).open()
    contact.first_name.fill("Hung")
    contact.last_name.fill("Le")
    contact.email.fill("hung@example.com")
    contact.message.fill(
        "This is a test message with more than fifty characters to validate the subject field."
    )
    contact.submit()
    expect(page.get_by_test_id("subject-error")).to_have_text("Subject is required")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_ai_contact_non_empty_attachment_shows_error(page, tmp_path):
    sample_file = tmp_path / "note.txt"
    sample_file.write_text("non-empty content", encoding="utf-8")

    contact = ContactPage(page).open()
    contact.fill_form(
        first="Hung",
        last="Le",
        email="hung@example.com",
        subject="webmaster",
        message="This is a test message with more than fifty characters to validate attachment size.",
    )
    contact.attach(str(sample_file))
    contact.submit()
    expect(page.get_by_test_id("attachment-error")).to_have_text("File should be empty.")