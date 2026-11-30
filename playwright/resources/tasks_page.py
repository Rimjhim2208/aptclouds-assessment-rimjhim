import re

from resources.BasePage import BasePage
from playwright.sync_api import Page


class TaskPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def task_link(self, subject: str, opportunity_name: str):
        pattern = re.compile(
            rf"{re.escape(subject)}\s+{re.escape(opportunity_name)}"
        )
        return self.page.get_by_role("link", name=pattern)

    def detail_field(self, label: str):
        return (
            self.page.get_by_role("main")
            .get_by_role("listitem")
            .filter(has_text=label)
            .locator("visible=true")
        )

    @property
    def task_assigned_to(self):
        return self.detail_field("Assigned To")

    @property
    def task_due_date(self):
        return self.detail_field("Due Date")