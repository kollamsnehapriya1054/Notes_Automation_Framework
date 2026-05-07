from api.api_client import APIClient

# Validates delete operation using invalid note ID
def test_delete_invalid_note():

    api_client = APIClient()

    invalid_note_id = "123456789"

    response = api_client.delete_note(
        invalid_note_id
    )

    assert response.status_code in [400, 404]