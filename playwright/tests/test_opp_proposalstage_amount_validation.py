from resources.home_page import HomePage
from resources.opportunity_page import OpportunityPage
from base_test import base_test_login
from playwright.sync_api import Page
from utils.logger import logger
from faker import Faker
import time
import pytest

@pytest.mark.smoke
def test_opp_proposal_stage_amount_validation(logged_in_chrome : Page) :
    logger.info("test function for opportunity creation for proposal stage created")

    base_test_login(logged_in_chrome)
    logger.info("logged-in into org successfully")  

    home_page = HomePage(logged_in_chrome)

    home_page.opportunities_tab.click()
    logger.info("clicked on opportunities tab")

    opportunity_page = OpportunityPage(logged_in_chrome)  

    opportunity_page.opportunity_new_button.click()
    logger.info("clicked on opportunity new button")

    opportunity_page.opportunity_name_text_box.click()
    logger.info("clicked on opportunity name text box")

    fake=Faker()

    random_name = fake.first_name()
    opportunity_page.opportunity_name_text_box.fill(f"{random_name}")
    logger.info(f"entered {random_name} as last name in opportunity's name text box") 

    opportunity_page.close_date_field.click()
    logger.info("clicked on close date field")

    opportunity_page.today_button.click()
    logger.info("Selected today's date")

    opportunity_page.opportunity_stage_dropdown.click()
    logger.info("clicked on opportunity stage dropdown")

    opportunity_page.proposal_stage_option.click()
    logger.info("selected proposal stage")

    opportunity_page.opportunity_save_button.click()
    logger.info("clicked on opportunity save button")
    time.sleep(2)

    assert opportunity_page.amount_validation_error_text.is_visible() , "amount validation error didn't show up"

    opportunity_page.amount_textbox.click()
    logger.info("clicked on amount text box")

    fake= Faker()

    random_amount = fake.random_int(min=500 , max=1000)
    opportunity_page.amount_textbox.fill(f"{random_amount}")
    logger.info(f"entered {random_amount} in opportunity's amount text box")

    opportunity_page.opportunity_save_button.click()
    logger.info("clicked on opportunity save button")
    logger.info("opportunity saved successfully with proposal stage and amount")

    
    



    



