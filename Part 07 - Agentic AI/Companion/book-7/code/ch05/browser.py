import os
from typing import Literal

from playwright.sync_api import expect, sync_playwright
from pydantic import BaseModel

PAGE = """
<label>Book title <input type="search"></label>
<button onclick="findBook()">Search</button>
<p role="status">Ready</p>
<script>
function findBook() {
  const q = document.querySelector('input').value;
  const out = document.querySelector('[role=status]');
  setTimeout(() => {
    out.textContent = q === 'Queues' ? 'B7 | Queues' : 'None';
  }, 80);
}
</script>
"""


class Step(BaseModel, extra="forbid"):
    action: Literal["search"]
    title: Literal["Queues"]


class FakeModel:
    def decide(self) -> Step:
        return Step(action="search", title="Queues")


def lookup(step: Step) -> str:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH")
        )
        try:
            ctx = browser.new_context(
                offline=True, service_workers="block"
            )
            page = ctx.new_page()
            page.set_default_timeout(3000)
            page.set_content(PAGE)
            page.get_by_role("searchbox", name="Book title").fill(
                step.title
            )
            page.get_by_role(
                "button", name="Search", exact=True
            ).click()
            result = page.get_by_role("status")
            expect(result).to_have_text("B7 | Queues", timeout=3000)
            return result.inner_text()
        finally:
            browser.close()


if __name__ == "__main__":
    print(lookup(FakeModel().decide()))
