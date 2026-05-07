import time

from pages.login_page import LoginPage

from config.config import BASE_URL

# Validates invalid login error handling
def test_invalid_login(driver):

    login_page = LoginPage(driver)

    login_page.open_url(BASE_URL)

    login_page.login(

        "invalid@gmail.com",

        "wrongpassword"
    )

    time.sleep(5)

    current_url = driver.current_url

    assert "login" in current_url.lower()