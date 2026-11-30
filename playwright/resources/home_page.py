from resources.BasePage import BasePage
from playwright.sync_api import Page 

class HomePage(BasePage):
    def __init__(self , page : Page) -> None:
        super().__init__(page) 

    @property
    def leads_tab(self):
     return self.page.locator("//span[@class='slds-truncate'][normalize-space()='Leads']")  

    @property
    def opportunities_tab(self):
     return self.page.locator("//a[@title='Opportunities']")  

    @property
    def tasks_tab(self):
       return self.page.locator("//span[normalize-space()='Tasks']")

    