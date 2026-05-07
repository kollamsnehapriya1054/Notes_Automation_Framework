import os

import pytest


pytest_plugins = [
    "fixtures.browser_setup"
]


@pytest.hookimpl(hookwrapper=True)

def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            screenshots_dir = "screenshots"

            os.makedirs(
                screenshots_dir,
                exist_ok=True
            )

            file_name = (
                f"{item.name}.png"
            )

            file_path = os.path.join(
                screenshots_dir,
                file_name
            )

            driver.save_screenshot(
                file_path
            )