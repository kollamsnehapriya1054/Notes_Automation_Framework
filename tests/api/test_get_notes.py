from api.api_client import APIClient

from utils.performance_helper import (
    measure_execution_time,
    validate_performance
)

# Validates fetching all notes via API
def test_get_all_notes():

    api_client = APIClient()

    response, execution_time = measure_execution_time(

        api_client.get_notes
    )

    assert response.status_code == 200

    assert validate_performance(
        execution_time,
        threshold=10
    )