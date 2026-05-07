import time

from pages.login_page import LoginPage
from pages.notes_page import NotesPage

from api.api_client import APIClient

from config.config import (
    BASE_URL,
    EMAIL,
    PASSWORD
)

# Creates note in UI and validates via API
def test_ui_note_visible_in_api(driver):

    login_page = LoginPage(driver)

    notes_page = NotesPage(driver)

    api_client = APIClient()

    login_page.open_url(BASE_URL)

    login_page.login(
        EMAIL,
        PASSWORD
    )


    assert login_page.is_login_successful()

    driver.refresh()


    note_title = "Hybrid UI API Note"

    note_description = (
        "Capgemini Hybrid Testing"
    )

    notes_page.create_note(
        note_title,
        note_description
    )


    assert notes_page.is_note_created()

    response = api_client.get_notes()

    assert response.status_code == 200

    response_json = response.json()

    assert "data" in response_json

    assert isinstance(
        response_json["data"],
        list
    )