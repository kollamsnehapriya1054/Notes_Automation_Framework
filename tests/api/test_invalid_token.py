import requests

from config.config import API_URL

# Validates unauthorized access using invalid token
def test_get_notes_with_invalid_token():

    headers = {

        "x-auth-token": "invalid_token"
    }

    response = requests.get(

        f"{API_URL}/notes",

        headers=headers
    )

    assert response.status_code == 401