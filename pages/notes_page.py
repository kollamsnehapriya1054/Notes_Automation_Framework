from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import Select

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage

from utils.wait_helper import WaitHelper


class NotesPage(BasePage):

    ADD_NOTE_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Add Note')]"
    )

    CATEGORY_DROPDOWN = (
        By.ID,
        "category"
    )

    TITLE_INPUT = (
        By.ID,
        "title"
    )

    DESCRIPTION_INPUT = (
        By.ID,
        "description"
    )

    CREATE_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Create')]"
    )

    SEARCH_BOX = (
        By.XPATH,
        "//input[@placeholder='Search notes...']"
    )

    # Click Add Note button
    def click_add_note(self):

        self.click_element(
            self.ADD_NOTE_BUTTON
        )

    # Click Create button
    def click_save_note(self):

        create_button = WebDriverWait(

            self.driver,

            10

        ).until(

            EC.element_to_be_clickable(
                self.CREATE_BUTTON
            )
        )

        self.driver.execute_script(

            "arguments[0].scrollIntoView(true);",

            create_button
        )

        self.driver.execute_script(

            "arguments[0].click();",

            create_button
        )

    # Create new note
    def create_note(

        self,

        title,

        description
    ):

        self.click_add_note()

        dropdown = WaitHelper.wait_for_visibility(

            self.driver,

            self.CATEGORY_DROPDOWN
        )

        select = Select(dropdown)

        select.select_by_visible_text(
            "Home"
        )

        self.enter_text(
            self.TITLE_INPUT,
            title
        )

        self.enter_text(
            self.DESCRIPTION_INPUT,
            description
        )

        self.click_save_note()

        WebDriverWait(

            self.driver,

            10

        ).until(

            EC.invisibility_of_element_located(
                self.CREATE_BUTTON
            )
        )

    # Verify search box visible
    def is_note_created(self):

        try:

            WaitHelper.wait_for_visibility(

                self.driver,

                self.SEARCH_BOX
            )

            return True

        except:

            return False

    # Search created note
    def search_note(

        self,

        note_title
    ):

        note_result = (
            By.XPATH,
            f"//*[contains(text(),'{note_title}')]"
        )

        try:

            WebDriverWait(

                self.driver,

                10

            ).until(

                EC.presence_of_element_located(
                    self.SEARCH_BOX
                )
            )

            search_box = self.driver.find_element(
                *self.SEARCH_BOX
            )

            search_box.clear()

            search_box.send_keys(
                note_title
            )

            WaitHelper.wait_for_visibility(

                self.driver,

                note_result
            )

            return True

        except:

            return False