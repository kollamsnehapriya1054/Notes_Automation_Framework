import requests

from requests.adapters import HTTPAdapter

from urllib3.util.retry import Retry

from config.config import (
    API_URL,
    EMAIL,
    PASSWORD
)


class APIClient:

    def __init__(self):

        self.session = requests.Session()

        retry_strategy = Retry(

            total=3,

            backoff_factor=2,

            status_forcelist=[
                429,
                500,
                502,
                503,
                504
            ],

            allowed_methods=[
                "GET",
                "POST",
                "DELETE"
            ]
        )

        adapter = HTTPAdapter(
            max_retries=retry_strategy
        )

        self.session.mount(
            "https://",
            adapter
        )

        self.token = self.get_token()

    # Deletes note using note ID
    def get_token(self):

        payload = {

            "email": EMAIL,

            "password": PASSWORD
        }

        response = self.session.post(

            f"{API_URL}/users/login",

            json=payload,

            verify=False,

            timeout=30
        )

        response_json = response.json()

        return response_json["data"]["token"]

    def get_headers(self):

        return {

            "x-auth-token": self.token
        }

    # Fetches all notes from API
    def get_notes(self):

        return self.session.get(

            f"{API_URL}/notes",

            headers=self.get_headers(),

            verify=False,

            timeout=30
        )

    # Deletes note using note ID
    def delete_note(self, note_id):

        return self.session.delete(

            f"{API_URL}/notes/{note_id}",

            headers=self.get_headers(),

            verify=False,

            timeout=30
        )