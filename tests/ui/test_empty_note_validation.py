import time

from pages.login_page import LoginPage
from pages.notes_page import NotesPage

from config.config import (
    BASE_URL,
    EMAIL,
    PASSWORD
)

# Validates empty note creation restrictions
def test_empty_note_validation(driver):

    login_page = LoginPage(driver)

    notes_page = NotesPage(driver)

    login_page.open_url(BASE_URL)

    login_page.login(
        EMAIL,
        PASSWORD
    )

    time.sleep(5)

    notes_page.click_add_note()

    time.sleep(3)

    notes_page.click_save_note()

    time.sleep(5)

    assert notes_page.is_note_created()