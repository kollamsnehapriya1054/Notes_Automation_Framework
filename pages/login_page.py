from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):

    EMAIL_INPUT = (
        By.NAME,
        "email"
    )

    PASSWORD_INPUT = (
        By.NAME,
        "password"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    ADD_NOTE_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Add Note')]"
    )

    ERROR_MESSAGE = (
        By.CLASS_NAME,
        "alert-danger"
    )

    def login(self, email, password):

        self.enter_text(
            self.EMAIL_INPUT,
            email
        )

        self.enter_text(
            self.PASSWORD_INPUT,
            password
        )

        self.click_element(
            self.LOGIN_BUTTON
        )

    def is_login_successful(self):

        try:

            self.wait.until(
                lambda driver:
                "notes/app" in driver.current_url
            )

            return True

        except:

            return False

    def is_error_message_displayed(self):

        try:

            self.wait.until(

                EC.visibility_of_element_located(
                    self.ERROR_MESSAGE
                )
            )

            return True

        except:

            return False