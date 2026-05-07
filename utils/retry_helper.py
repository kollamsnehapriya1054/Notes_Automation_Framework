# Retry utility for flaky operations

import time


def retry_operation(

    operation,

    retries=3,

    delay=2
):
    # Retry operation multiple times
    for attempt in range(retries):

        try:

            return operation()

        except Exception as e:

            print(

                f"Retry attempt {attempt + 1} failed: {e}"
            )
            
            # Wait before retrying
            time.sleep(delay)

    raise Exception(
        "Operation failed after retries"
    )