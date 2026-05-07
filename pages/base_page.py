from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from utils.self_healing import SelfHealingLocator


class BasePage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 15)

    # Opens application URL
    def open_url(self, url):

        self.driver.get(url)

    # Clicks web element using self-healing mechanism
    def click_element(

        self,

        locator,

        fallback_locator=None
    ):

        element = SelfHealingLocator.find_element(

            self.driver,

            locator,

            fallback_locator
        )

        self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            element
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )
        
    # Enters text into input fields
    def enter_text(

        self,

        locator,

        text,

        fallback_locator=None
    ):

        element = SelfHealingLocator.find_element(

            self.driver,

            locator,

            fallback_locator
        )

        element.clear()

        element.send_keys(text)