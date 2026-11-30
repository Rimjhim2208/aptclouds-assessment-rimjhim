from resources.BasePage import BasePage
from playwright.sync_api import Page 

class LeadsPage(BasePage):
    def __init__(self , page : Page) -> None:
        super().__init__(page)

    @property
    def lead_new_button(self):
        return self.page.locator("//button[normalize-space()='New']")

    @property
    def salutation_droplist_button(self):
        return self.page.locator("//lightning-picklist[@class='slds-size_1-of-1']//div[@role='none']//lightning-primitive-icon[@exportparts='icon']//*[name()='svg']//*[name()='path' and contains(@d,'M83 140h35')]")

    @property
    def salutation_options(self):
       return self.page.get_by_role("option")

    @property
    def first_name_textbox(self):
        return self.page.locator(" //input[@name='firstName']")

    @property
    def last_name_textbox(self):
        return self.page.locator("//input[@name='lastName']")

    @property
    def company_name_textbox(self):
        return self.page.locator("//input[@name='Company']")

    @property
    def lead_save_button(self):
        return self.page.locator("//button[@name='SaveEdit']")

    @property
    def required_email_or_phone_error_text(self):
        return self.page.locator("//ul[contains(@class,'errorsList')]/li[normalize-space()='Please enter either Email or Phone number for this Lead.']")

    @property
    def email_textbox(self):
        return self.page.locator("//input[@name='Email']")

    @property
    def phone_textbox(self):
        return self.page.locator("//input[@name='Phone']")

    @property
    def show_more_options_dropdown(self):
        return self.page.locator("//button[.//span[text()='Show more actions']]")

    @property
    def convert_option(self):
       return self.page.locator(
        'lightning-menu-item[data-target-selection-name="sfdc:StandardButton.Lead.Convert"] '
        'a[role="menuitem"]:visible'
    )

    @property
    def convert_button(self):
        return self.page.locator("//button[contains(@class, 'slds-button_brand') and normalize-space()='Convert']")

    @property
    def conversion_message(self):
        return self.page.locator("//h2[@id='leadConvertedTitle' and normalize-space()='Your lead has been converted']")