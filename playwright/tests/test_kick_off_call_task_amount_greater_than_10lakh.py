from resources.home_page import HomePage
from resources.opportunity_page import OpportunityPage
from resources.tasks_page import TaskPage
from base_test import base_test_login
from playwright.sync_api import Page , expect
from utils.logger import logger
from faker import Faker
from datetime import datetime, timedelta
import pytest

TASK_SUBJECT = "Kickoff call"
ACCOUNT_OWNER = "Rimjhim Chawla"

@pytest.mark.smoke
def test_kick_off_call_task_amount_greater_than_10lakh(logged_in_chrome : Page) :
    logger.info("test function for kick off call task created")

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

    opportunity_name =  f"{fake.first_name()} {fake.random_int(1000, 9999)}"
    opportunity_page.opportunity_name_text_box.fill(f"{opportunity_name}")
    logger.info(f"Entered opportunity name: {opportunity_name}")

    opportunity_page.account_selectbox.click()
    opportunity_page.first_account_option.click()
    logger.info("Selected first account")

    opportunity_page.page.keyboard.press("Enter") 
    logger.info("selected test account")

    opportunity_page.amount_textbox.click()
    logger.info("clicked on amount text box")

    fake= Faker()

    random_amount = fake.random_int(min=1000001 , max=5000000)
    opportunity_page.amount_textbox.fill(f"{random_amount}")
    logger.info(f"entered {random_amount} in opportunity's amount text box")

    opportunity_page.close_date_field.click()
    logger.info("clicked on close date field")

    opportunity_page.today_button.click()
    expect(opportunity_page.close_date_field).not_to_have_value("")
    close_date = datetime.strptime(
    opportunity_page.close_date_field.input_value(), "%m/%d/%Y"
)
    logger.info(f"Selected close date: {close_date:%m/%d/%Y}")
    logger.info("Selected today's date")

    opportunity_page.opportunity_stage_dropdown.click()
    logger.info("clicked on opportunity stage dropdown")

    opportunity_page.closed_won_option.click()
    logger.info("selected closed won stage")

    opportunity_page.opportunity_save_button.click()
    logger.info("clicked on opportunity save button")

    home_page.tasks_tab.click()
    logger.info("clicked on tasks tab")

    task_page = TaskPage(logged_in_chrome)

    expect(logged_in_chrome.locator("//button[@name='SaveEdit']")).to_be_hidden(
        timeout=30_000
    )
    logger.info("Opportunity saved")

    home_page.tasks_tab.click()
    logger.info("Clicked on Tasks tab")

    task_link = task_page.task_link(TASK_SUBJECT, opportunity_name)
    expect(task_link, "Kickoff call task was not created").to_be_visible(timeout=30_000)
    task_link.click()
    logger.info("PASS: Kickoff call task created")

    expect(
        task_page.task_assigned_to, "Task is not assigned to the Account Owner"
    ).to_contain_text(ACCOUNT_OWNER, timeout=30_000)
    logger.info("PASS: Task assigned to Account Owner")

    due = close_date + timedelta(days=2)
    expected_due_date = f"{due.month}/{due.day}/{due.year}"

    expect(
        task_page.task_due_date, "Due Date is not 2 days after close date"
    ).to_contain_text(expected_due_date)
    logger.info(f"PASS: Due date is {expected_due_date}")


    
    

 