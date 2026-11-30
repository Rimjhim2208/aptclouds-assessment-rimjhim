from faker import Faker
from playwright.sync_api import Page, expect
from base_test import base_test_login
from resources.home_page import HomePage
from resources.opportunity_page import OpportunityPage
from utils.logger import logger
import pytest

TASK_SUBJECT = "Kickoff call"
AMOUNT = 1000000 

@pytest.mark.smoke
def test_no_task_for_exact_amount(logged_in_chrome: Page):
    base_test_login(logged_in_chrome)
    logger.info("Logged into org")

    home_page = HomePage(logged_in_chrome)
    opportunity_page = OpportunityPage(logged_in_chrome)
    fake = Faker()

    home_page.opportunities_tab.click()
    opportunity_page.opportunity_new_button.click()
    logger.info("Opened new opportunity form")

    opportunity_name = f"{fake.first_name()} {fake.random_int(1000, 9999)}"
    opportunity_page.opportunity_name_text_box.fill(opportunity_name)

    opportunity_page.account_selectbox.click()
    opportunity_page.first_account_option.click()

    opportunity_page.amount_textbox.fill(str(AMOUNT))
    logger.info(f"Entered amount: {AMOUNT}")

    opportunity_page.close_date_field.click()
    opportunity_page.today_button.click()

    opportunity_page.opportunity_stage_dropdown.click()
    opportunity_page.closed_won_option.click()
    logger.info("Selected Closed Won stage")

    opportunity_page.opportunity_save_button.click()
    
    logged_in_chrome.wait_for_url("**/lightning/r/**/view**", timeout=30_000)
    logger.info(f"PASS: Opportunity saved: {opportunity_name}")

    logged_in_chrome.reload()
    opportunity_page.activity_tab.click()

    expect(opportunity_page.no_activity_message, "Activities panel is not empty or did not load",).to_be_visible(timeout=30_000)

    expect( opportunity_page.activity_link(TASK_SUBJECT), "Kickoff call task should NOT be created for exactly 10,00,000",).to_have_count(0)
    logger.info("PASS: No Kickoff call task created")