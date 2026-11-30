from tests.base_test import base_test_login , base_test_lead_creation_with_both_phone_and_email
from utils.logger import logger
from playwright.sync_api import Page
from resources.lead_page import LeadsPage
import time
import pytest

@pytest.mark.smoke
def test_lead_conversion(logged_in_chrome: Page):
    logger.info("test property function created")

    base_test_login(logged_in_chrome)
    logger.info("logged-in into org successfully")

    base_test_lead_creation_with_both_phone_and_email(logged_in_chrome) 

    leads_page = LeadsPage(logged_in_chrome)

    leads_page.show_more_options_dropdown.click()
    logger.info("clicked on show more options button")

    leads_page.convert_option.click()
    logger.info("clicked on convert option")
    time.sleep(2)

    leads_page.convert_button.click()
    logger.info("click on convert button")
    logger.info("lead converted into account , opportunity and contact successfully")
    time.sleep(2)

    assert leads_page.conversion_message.is_visible() , "lead conversion message didn't show up"




    
