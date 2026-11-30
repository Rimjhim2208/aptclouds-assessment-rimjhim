from resources.BasePage import BasePage
from playwright.sync_api import Page 
import re

class OpportunityPage(BasePage):
    def __init__(self , page : Page) -> None:
        super().__init__(page)

    @property
    def opportunity_new_button(self):
        return self.page.locator("//a[@role='button' and @title='New']")

    @property
    def opportunity_name_text_box(self):
        return self.page.locator("//input[@name='Name']")

    @property
    def opportunity_stage_dropdown(self):
        return self.page.locator("//button[@role='combobox' and @aria-label='Stage']")

    @property
    def proposal_stage_option(self):
        return self.page.locator("//lightning-base-combobox-item[@data-value='Proposal/Price Quote']")

    @property
    def closed_won_option(self):
        return self.page.locator(
            'lightning-base-combobox-item[data-value="Closed Won"]:visible'
        )
    
    @property
    def close_date_field(self):
        return self.page.locator("//input[@name='CloseDate']")

    @property
    def today_button(self):
        return self.page.get_by_role("button", name="Today", exact=True)

    @property
    def opportunity_save_button(self):
        return self.page.locator("//button[@name='SaveEdit']")

    @property
    def amount_validation_error_text(self):
        return self.page.locator("//ul[contains(@class, 'errorsList')]/li[normalize-space()='Please enter Opportunity Amount from Proposal stage onward.']")

    @property
    def amount_textbox(self):
        return self.page.locator("//input[@name='Amount']")

    @property
    def account_selectbox(self):
        return self.page.locator("//input[@aria-label='Account Name']")

    @property
    def first_account_option(self):
        return self.page.locator(
            'lightning-base-combobox-item[data-value^="001"]:visible'
        ).first

    @property
    def activity_tab(self):
        return self.page.get_by_role("tab", name="Activity", exact=True)

    @property
    def no_activity_message(self):
        return self.page.get_by_text(
            re.compile("No activities to show|No next steps", re.I)
        ).locator("visible=true").first

    def activity_link(self, subject: str):
        return self.page.get_by_role("link", name=subject).locator("visible=true")

    def stage_option(self, stage: str):
        return self.page.locator(
            f'lightning-base-combobox-item[data-value="{stage}"]:visible'
        )

    @property
    def past_close_date_error(self):
        return self.page.get_by_text(
            "Close Date cannot be in the past for an open Opportunity."
        ).locator("visible=true").first

    @property
    def qualification_stage_option(self):
        return self.page.locator("//lightning-base-combobox-item[@data-value='Qualification']")