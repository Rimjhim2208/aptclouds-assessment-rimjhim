from resources.home_page import HomePage
from resources.lead_page import LeadsPage
from base_test import base_test_login
from playwright.sync_api import Page
from utils.logger import logger
import random
from faker import Faker
import pytest

@pytest.mark.smoke
def test_lead_creation_with_both_phone_and_email(logged_in_chrome : Page):
    logger.info("test function for lead creation with both phone and email")

    base_test_login(logged_in_chrome)
    logger.info("logged-in into org successfully")  

    home_page = HomePage(logged_in_chrome)

    home_page.leads_tab.click()
    logger.info("clicked on Leads tab")

    leads_page = LeadsPage(logged_in_chrome)

    leads_page.lead_new_button.click()
    logger.info("Clicked on new lead button")

    leads_page.salutation_droplist_button.click()
    logger.info("clicked on salutation droplist")

    leads_page.salutation_options.first.wait_for(state="visible")
    options = leads_page.salutation_options
    random_index = random.randrange(options.count())
    random_option = options.nth(random_index)
    logger.info(f"{random_option}from salutation droplist selected")

    print("Selected Salutation:", random_option.inner_text())
    logger.info("printed selected salutation successfully")
    random_option.click()

    leads_page.first_name_textbox.click()
    logger.info("click on lead's first name text box")

    leads_page.first_name_textbox.fill("test")
    logger.info("entered test in first name text box of lead")

    leads_page.last_name_textbox.click()
    logger.info("clicked on lead's last name text box")

    fake = Faker()

    random_last_name = fake.first_name()
    leads_page.last_name_textbox.fill(f"{random_last_name}")
    logger.info(f"entered {random_last_name} as last name in contact's last name text box")

    leads_page.company_name_textbox.click()
    logger.info("clicked on company name text box")

    leads_page.company_name_textbox.fill("test_company")
    logger.info("entered test_company in company name textbox") 

    leads_page.phone_textbox.click()
    logger.info("clicked on Lead's phone text box")

    random_phone_number = fake.random_int(min=7000000000 , max=9000000000)

    leads_page.phone_textbox.fill(f"{random_phone_number}")
    logger.info(f"entered {random_phone_number} in lead's phone text box")

    max_scrolls = 1
    scroll_count = 0 

    while scroll_count < max_scrolls:

        print("Scrolling...", scroll_count + 1)

        if leads_page.email_textbox.is_visible():
         break

        # Scroll down using mouse wheel
        leads_page.page.mouse.wheel(0, 800)
        scroll_count += 1

        print("Scrolling completed")
        logger.info("successfully scrolled the lead record page")

    leads_page.email_textbox.click()
    logger.info("clicked on Lead's email text box")

    leads_page.email_textbox.fill(f"{random_last_name}@test.com")
    logger.info(f"entered {random_last_name}@test.com in lead email's textbox ")
   
    leads_page.lead_save_button.click()
    logger.info("clicked on lead save button")
    

