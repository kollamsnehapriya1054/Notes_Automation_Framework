# Self-healing locator utility
# Tries fallback locator if primary locator fails

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SelfHealingLocator:

    @staticmethod
    def find_element(

        driver,

        primary_locator,

        fallback_locator=None
    ):
        # Wait object for dynamic synchronization
        wait = WebDriverWait(driver, 10)

        try:
            # Try primary locator first
            return wait.until(
                EC.visibility_of_element_located(
                    primary_locator
                )
            )

        except:
            # Use fallback locator if primary fails
            if fallback_locator:

                return wait.until(
                    EC.visibility_of_element_located(
                        fallback_locator
                    )
                )

            raise Exception(
                "Element not found"
            )