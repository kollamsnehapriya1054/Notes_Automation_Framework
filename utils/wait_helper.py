# WaitHelper provides reusable explicit waits

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


class WaitHelper:

    @staticmethod
    def wait_for_visibility(

        driver,

        locator,

        timeout=15
    ):
        # Wait until element becomes visible
        wait = WebDriverWait(
            driver,
            timeout
        )

        return wait.until(
            EC.visibility_of_element_located(
                locator
            )
        )

    @staticmethod
    def wait_for_clickable(

        driver,

        locator,

        timeout=15
    ):
        # Wait until element becomes clickable
        wait = WebDriverWait(
            driver,
            timeout
        )

        return wait.until(
            EC.element_to_be_clickable(
                locator
            )
        )