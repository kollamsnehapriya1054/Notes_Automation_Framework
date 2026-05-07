import pytest

from selenium import webdriver

from selenium.webdriver.chrome.options import Options

from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import (
    ChromeDriverManager
)

from config.config import EXECUTION_MODE


@pytest.fixture(scope="function")
def driver():

    options = Options()

    if EXECUTION_MODE == "local":

        driver = webdriver.Chrome(

            service=Service(
                ChromeDriverManager().install()
            ),

            options=options
        )

    else:

        driver = webdriver.Remote(

            command_executor=
            "http://localhost:4444/wd/hub",

            options=options
        )

    driver.maximize_window()

    yield driver

    driver.quit()