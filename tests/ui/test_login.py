from pages.login_page import LoginPage

from config.config import (
    BASE_URL,
    EMAIL,
    PASSWORD
)

# Validates successful login functionality
def test_valid_login(driver):

    login_page = LoginPage(driver)

    login_page.open_url(BASE_URL)

    login_page.login(
        EMAIL,
        PASSWORD
    )

    assert login_page.is_login_successful()