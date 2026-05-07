import requests

from config.config import API_URL

# Validates invalid API login scenario
def test_invalid_login_api():

    payload = {

        "email": "wrong@gmail.com",

        "password": "wrongpassword"
    }

    response = requests.post(

        f"{API_URL}/users/login",

        json=payload
    )

    assert response.status_code == 401