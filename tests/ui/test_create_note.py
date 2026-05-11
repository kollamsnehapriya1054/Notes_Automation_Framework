from pages.login_page import LoginPage

from pages.notes_page import NotesPage

from utils.llm_testdata_generator import (
    LLMTestDataGenerator
)

from config.config import (
    BASE_URL,
    EMAIL,
    PASSWORD
)

# Validates note creation functionality
def test_create_note(driver):

    login_page = LoginPage(driver)

    notes_page = NotesPage(driver)

    login_page.open_url(BASE_URL)

    login_page.login(
        EMAIL,
        PASSWORD
    )

    assert login_page.is_login_successful()

    note_title = (
        LLMTestDataGenerator.generate_note_title()
    )

    note_description = (
        LLMTestDataGenerator.generate_note_description()
    )

    notes_page.create_note(
        note_title,
        note_description
    )

    assert notes_page.search_note(
    note_title
    )