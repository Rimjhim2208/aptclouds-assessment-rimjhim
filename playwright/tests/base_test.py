from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from conftest import AUTH_FILE
from utils.logger import logger
from resources.home_page import HomePage
from resources.lead_page import LeadsPage
import random
from faker import Faker

HOME_URL = (
    "https://orgfarm-01ac844d8a-dev-ed.develop.lightning.force.com/"
    "lightning/page/home"
)

def base_test_login(logged_in_chrome: Page):
    page = logged_in_chrome
    
     # Step 1: Open Salesforce Home using saved browser authentication
    page.goto(HOME_URL, wait_until="domcontentloaded", timeout=60000)
    
    # Step 2: Wait for the page to redirect or finish loading
    try:
        page.wait_for_load_state("domcontentloaded", timeout=30000)
    except PlaywrightTimeoutError:
        pass
    
        # Step 3: Give Salesforce time to complete its redirects
    try:
        page.wait_for_url( "**/lightning/**", timeout=30000)
    except PlaywrightTimeoutError:
        pass
    
        # Step 4: Print the current URL for debugging
    current_url = page.url
    print(f"\nCurrent URL: {current_url}")
    
        # Step 5: Check whether Salesforce is requesting authentication
    if (
            "login.salesforce.com" in current_url
            or "/login" in current_url.lower()
            or "verify" in current_url.lower()
        ):
        raise AssertionError(
                "\nSalesforce redirected to an authentication page.\n"
                "The saved browser session may be expired or invalid.\n"
                f"Current URL: {current_url}\n"
                f"Saved state file: {AUTH_FILE}\n"
                "Log in manually, complete MFA, and save a fresh "
                "browser storage state."
            )
    
    # Step 6: Confirm that Salesforce Lightning opened
    assert "/lightning/" in current_url, (
            "Salesforce Home did not open successfully.\n"
            f"Current URL: {current_url}"
        )
    
    # Step 7: Check that the page is not displaying a login form
    
    login_form = page.locator('input[name="username"]')
    
    assert login_form.count() == 0, (
            "Salesforce appears to be showing a login form instead "
            "of the Home page."
        )
    
    print("Salesforce Home opened using the saved browser session.")

def base_test_lead_creation_with_both_phone_and_email(logged_in_chrome : Page):
    logger.info("test function for lead creation with no contact created")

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

   

