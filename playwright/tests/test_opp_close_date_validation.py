from datetime import datetime, timedelta
import pytest
from faker import Faker
from playwright.sync_api import Page, expect
from base_test import base_test_login
from resources.home_page import HomePage
from resources.opportunity_page import OpportunityPage
from utils.logger import logger

@pytest.mark.smoke
@pytest.mark.parametrize(
    "stage, days, should_save",
    [
        ("Proposal", -4, False),   # open + past date    -> error
        ("Proposal", 0, True),     # open + today        -> pass
        ("Proposal", 6, True),     # open + future date  -> pass
        ("Closed Won", -4, True),  # closed + past date  -> pass
    ],
)
def test_opp_close_date_validation(logged_in_chrome: Page, stage, days, should_save):
    base_test_login(logged_in_chrome)
    logger.info("logged-in into org successfully")

    home_page = HomePage(logged_in_chrome)
    opportunity_page = OpportunityPage(logged_in_chrome)
    fake = Faker()

    home_page.opportunities_tab.click()
    opportunity_page.opportunity_new_button.click()
    logger.info("clicked on opportunity new button")

    opportunity_page.opportunity_name_text_box.fill(fake.first_name())
    opportunity_page.amount_textbox.fill("1500000")

    opportunity_page.account_selectbox.click()
    opportunity_page.first_account_option.click()
    logger.info("selected account")

    # Get Salesforce's today, then add or subtract days
    opportunity_page.close_date_field.click()
    opportunity_page.today_button.click()
    today = datetime.strptime(
        opportunity_page.close_date_field.input_value(), "%m/%d/%Y"
    )
    target = today + timedelta(days=days)
    close_date = f"{target.month}/{target.day}/{target.year}"

    opportunity_page.close_date_field.fill(close_date)
    opportunity_page.close_date_field.press("Tab")
    logger.info(f"entered close date: {close_date}")

    opportunity_page.opportunity_stage_dropdown.click()
    if stage == "Closed Won":
        opportunity_page.closed_won_option.click()
    else:
        opportunity_page.proposal_stage_option.click()
    logger.info(f"selected stage: {stage}")

    opportunity_page.opportunity_save_button.click()
    logger.info("clicked on opportunity save button")

    if should_save:
        expect(
            opportunity_page.opportunity_save_button, "Opportunity was not saved"
        ).to_be_hidden(timeout=30_000)
        logger.info("PASS: opportunity saved")
    else:
        expect(
            opportunity_page.past_close_date_error,
            "Past close date error was not displayed",
        ).to_be_visible(timeout=30_000)
        logger.info("PASS: past close date was blocked")