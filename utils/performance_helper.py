import time


def measure_execution_time(operation):

    start_time = time.time()

    result = operation()

    end_time = time.time()

    execution_time = end_time - start_time

    print(
        f"Execution Time: {execution_time:.2f} seconds"
    )

    return result, execution_time


def validate_performance(

    execution_time,

    threshold=2
):

    return execution_time <= threshold