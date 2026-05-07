from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

from utils.wait_helper import WaitHelper

# NotesPage contains note-related UI actions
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
        "//button[@type='submit']"
    )

    SEARCH_BOX = (
        By.XPATH,
        "//input[@placeholder='Search notes...']"
    )

    # Opens Add Note modal
    def click_add_note(self):

        self.click_element(
            self.ADD_NOTE_BUTTON
        )

    # Saves newly created note
    def click_save_note(self):

        self.click_element(
            self.CREATE_BUTTON
        )

    # Creates note using provided title and description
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

    # Validates note creation
    def is_note_created(self):

        try:

            WaitHelper.wait_for_visibility(

                self.driver,

                self.SEARCH_BOX
            )

            return True

        except:

            return False