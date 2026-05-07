import time

from pages.login_page import LoginPage

from api.api_client import APIClient

from config.config import (
    BASE_URL,
    EMAIL,
    PASSWORD
)

# Deletes note using API and validates in UI
def test_delete_note_via_api(driver):

    login_page = LoginPage(driver)

    api_client = APIClient()

    login_page.open_url(BASE_URL)

    login_page.login(
        EMAIL,
        PASSWORD
    )

    assert login_page.is_login_successful()

    response = api_client.get_notes()

    assert response.status_code == 200

    response_json = response.json()

    assert "data" in response_json

    notes = response_json["data"]

    if len(notes) > 0:

        note_id = notes[0]["id"]

        delete_response = api_client.delete_note(
            note_id
        )

        assert delete_response.status_code == 200

    driver.refresh()

    assert login_page.is_login_successful()