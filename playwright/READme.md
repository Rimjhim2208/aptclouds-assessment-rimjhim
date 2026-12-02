1. About the Project

As part of my Salesforce QA Assessment, I worked on automating important Salesforce functionalities using Python and Playwright.

The main idea behind this project was to reduce repetitive manual testing and check whether Salesforce behaves as expected when users perform different action.

2. Technologies Used

I used the following tools and technologies to build the automation:

Python: Used to write the automation scripts.

Playwright: Used to interact with Salesforce through the browser.

Pytest: Used to organize and execute test cases.

Faker: Used to generate random test data.

VS Code: Used for writing and managing the code.

3. What Did I Automate?

The automation mainly covers the following business requirements:

R1 – Lead Validation

Checked whether a Lead can be created with an Email address.

Checked whether a Lead can be created with only a Phone number.

Tried creating a Lead without Email and Phone.

Verified that Salesforce displays the expected validation message.

R2 – Opportunity Amount Validation

Checked whether Amount is mandatory from the Proposal stage onward.

Tried saving an Opportunity without entering an Amount.

Verified that the record can be saved after entering a valid Amount.

R3 – Opportunity Close Date Validation

Checked whether an open Opportunity can be saved with a past Close Date.

Verified that past dates are rejected for open Opportunities.

Checked that today's and future dates are accepted.

Verified that closed Opportunities can have past Close Dates.

R4 – Automatic Kickoff Task Creation

Checked whether a Kickoff call Task is created when an Opportunity is Closed Won with an Amount greater than ₹10,00,000.

Verified that the Task is assigned to the Account Owner.

Checked whether the Task due date is two days after creation.

Verified that no Task is created when the Amount is exactly ₹10,00,000.

Checked whether duplicate Tasks are created when an existing Opportunity is updated.

4. How I Organized the Automation

I followed the Page Object Model (POM) approach to keep the code organized and reusable.

Instead of writing all browser actions directly inside test cases, I separated page-related actions into different Python files.

