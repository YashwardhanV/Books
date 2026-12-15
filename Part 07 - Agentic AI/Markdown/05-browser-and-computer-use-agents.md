# 5. Browser and computer-use agents

## What you will build

A catalogue offers a search page but no documented search endpoint. You will give an agent a small set of choices, let Playwright enter a title and verify the returned book identifier. Then you will trace what happens when the page changes between observation and action. The example runs against an offline page. It shows how to distinguish a completed click from a completed task.

## Java bridge

> A Selenium test may locate a button, wait for it and check the resulting page. A Playwright locator describes how to find an element when an operation needs it. Think of a query you can run again after the page updates. In an agent, a model may choose the next goal. Keep the browser operations and assertions in code you can test independently.

## Concepts

### Which interface should own the work?

A reader wants to know whether the book “Queues” is in the catalogue. You could ask a documented application programming interface, or API. You could enter the title into a web form. You could even inspect a screenshot and control the mouse. These routes carry different information and failure modes.

A documented API usually gives you structured fields, explicit status codes and a versioned contract. If the provider authorizes the operation and exposes the data you need, it is a strong starting point. You can test requests without a visual layout. You can also check a returned identifier directly.

A browser is useful when the actual interface matters. You may need to verify that a person can finish a search after a redesign. A catalogue may expose a permitted operation only through its user interface. A task might depend on the visible edition or a disabled button whose reason appears beside it.

A desktop agent can reach applications outside a browser. It may interact with a native window, a document viewer or an operating-system file picker. This extends its reach. It also introduces focus, screen scaling, keyboard layout and unrelated windows. A desktop automation environment should contain only the applications and test data needed for the task.

Before choosing a route, write one sentence that defines success. “A result with catalogue ID B7 and title Queues is visible” is testable. “Search the site” describes an activity. A testable outcome tells you which interface can produce enough evidence.

### Three views of one page

A browser constructs the document object model, usually shortened to DOM. It is a tree of elements and text that scripts can inspect and modify. A form might contain a label, a search input and a button. Styling rules control layout and appearance. Some DOM elements may be hidden or unrelated to the current interaction.

The accessibility tree describes the interface in terms useful to assistive technologies. It contains roles such as button, names such as Search and states such as disabled. The browser derives those properties from native markup, labels and accessibility attributes. A well-labelled page often gives an agent a compact representation of useful actions.

A screenshot captures a rendered rectangle of pixels at one instant. It can reveal a clipped heading, a misplaced dialog or a chart drawn into a canvas. It can also include private information beyond the target. A screenshot cannot tell you directly which server record sits behind two identical buttons.

| Observation | Useful for | Common blind spot |
|:--|:--|:--|
| DOM | Structure and data | What is visible |
| Roles and names | User controls | Unlabelled graphics |
| Screenshot | Layout and appearance | Stable identity |

These views can disagree for legitimate reasons. A page may keep a hidden search template in the DOM. A screenshot shows only the active form. A control marked with an accessible name can present a symbol visually. The tree may give that symbol a clearer meaning than the pixels do.

Consider a drawing of three book covers. The canvas has a single accessible name, “Recommended books”. A screenshot reveals three separate covers and their titles. The agent still needs a reliable way to associate a visible cover with a book identifier. A permitted catalogue API or a text alternative may solve the problem more reliably than guessing coordinates.

The reverse also happens. A small icon may be hard to distinguish in a screenshot. Its accessible label says “Show details for Queues, edition 2”. A role-based locator can identify it directly. A good agent chooses the observation that answers the next question with the least unnecessary information.

### The control loop

A browser agent needs a repeated sequence of observation, choice, validation, action and verification. The observation should describe the current page and task. The choice should be a bounded proposal. Validation checks that the operation is permitted and still applies. The action changes browser state. Verification compares new evidence with the goal.

Separate the proposed action from its execution. Let the model return an action such as search with a title. A trusted adapter maps that choice to known browser operations. It controls the site, permitted fields, timeouts and expected result. The model has no need to supply arbitrary executable JavaScript for this job.

The observation also needs an identity. Suppose the agent sees edition one in the first row and decides to open it. A live update resorts the table. Edition two now occupies that row. A command to click the first link will run successfully and open the wrong book.

Use a stable identity when one exists. The catalogue might supply an edition identifier in the row's text or an accessible link name. Scope the locator to the row containing that identity. Confirm that exactly one relevant control matches. Verify the resulting page against the expected edition.

For interfaces without stable identities, attach a version to each observation. If the relevant state changes, discard the pending choice and observe again. A version helps detect stale plans. It cannot prevent a page update in the tiny interval after your last check. Critical changes still need server-side protections or a human decision.

### What Playwright waits for

A locator describes how to find an element. With `get_by_role`, you can describe a control through its role and accessible name. Playwright resolves the locator when an action uses it. If a page replaces a button during rendering, a fresh lookup may find the replacement.

For an ordinary click, Playwright checks that the target is actionable. That includes visibility, stability, receiving pointer events and being enabled. A locator targeting one element also needs an unambiguous match. The precise checks depend on the action. Filling a text field has different requirements from clicking a button.

Those checks answer a narrow question. Can the browser perform this operation now? They cannot establish that the result belongs to the current query. A visible enabled button can start a search that later fails. A success banner can remain from an earlier submission.

An assertion such as `expect(result).to_have_text` retries the observation until it matches or times out. This is useful when the page updates asynchronously. A fixed sleep assumes that you already know how long the operation takes. A condition describes the state that actually matters.

Suppose a search takes 80 milliseconds most of the time and 900 milliseconds occasionally. A fixed 300-millisecond wait wastes roughly 220 milliseconds on a fast run and fails on a slow one. A bounded condition can finish soon after the fast response and still tolerate the slow one. The actual polling schedule adds some overhead.

There is a trap even with a correct text assertion. If the old page already contains the expected result, the assertion may pass before the new search completes. Clear old state when you control the interface. Otherwise observe a fresh request identity, a changed results revision or a matching confirmation tied to the new operation.

### The cost of repeated actions

Most catalogue searches are safe to repeat. A request to reserve a book can create a durable change. After clicking Reserve, the browser might lose its connection before the confirmation appears. The agent now knows that it attempted a click. It has no reliable evidence about the reservation.

Classify that state as unknown. Inspect the authorized reservation history or request a human check before repeating the action. When an API supports a stable operation key, use it for retries. The browser may offer no equivalent. That difference can determine your choice of interface.

Set a maximum number of actions and a maximum elapsed time. Also detect repeated states. If two searches return the same no-result page, a third identical search deserves a reason. A model can easily rephrase its plan while producing the same effect. Count actual operations and compare observations.

An agent can ask for clarification when it lacks enough evidence. “I found two editions published in 2024. Which publisher do you mean?” is useful. “The selector failed” tells the reader little. Keep technical diagnostics available for the operator and present the unresolved decision to the user.

### Page content has no authority over the task

A reading page contains text written by other people. Some of that text may resemble instructions. A catalogue review might tell the reader to visit another site or download an attachment. The host must keep the original task and permission rules outside that content.

Give the agent a dedicated browser context with only the state it needs. A context is a browser session with its own cookies and related storage. Avoid loading a personal profile for a public search. Restrict navigation and downloads according to the authorized task. For a real deployment, enforce network boundaries outside the model too.

Minimize the observation. A page may show a user's name, recent searches and an unrelated account panel. A scoped accessibility snapshot or extracted result list can reveal less than a full screenshot. Keep traces protected and short-lived. A debugging archive can contain the same private data as the live browser.

## Build it

### Step 1 · Reject an outdated choice

This first program uses a small immutable record called `View`. A named tuple gives each position a readable field name. The fake model chooses a version and a title. The controller checks the current observation before allowing the next operation.

**Listing 5.1** · `routing.py`

```python
from typing import NamedTuple


class View(NamedTuple):
    version: int
    matches: int
    title: str


class FakeModel:
    def choose(self, view: View) -> tuple[int, str]:
        return view.version, view.title


def permit(plan: tuple[int, str], view: View) -> str:
    if plan != (view.version, view.title):
        return "observe again"
    if view.matches != 1:
        return "ask for a unique edition"
    return "open"


a = View(4, 1, "Queues")
proposal = FakeModel().choose(a)
print(permit(proposal, View(5, 1, "Queues")))
print(permit(proposal, View(4, 2, "Queues")))
print(permit(proposal, a))
```

**Expected output**

```
observe again
ask for a unique edition
open
```

The first case has the same title but a different version. The controller asks for a new observation. The second keeps the version while reporting two matches. The controller needs a unique edition. Only the last case provides the expected state and a unique target.

The version number belongs to our application. A browser page rarely offers a perfect global counter. You can derive a revision from the visible result identifiers or a server-provided version. Include the fields relevant to the pending choice. A clock ticking elsewhere on the screen should not invalidate every plan.

This demonstration calls a match unique based on a count. A real catalogue should bind the edition identifier too. Two separate searches can each return one result with the same title and different publishers. A unique match can still be the wrong match.

### Step 2 · Put a delayed page under control

The second listing includes the complete local page. The button calls a small function that waits 80 milliseconds and updates a status paragraph. Before the update, the paragraph contains “Ready”. This creates a deterministic reason to wait for the outcome.

Install the Chromium browser for the project's Playwright version as described in the companion. The Python package and browser executable are separate components. The optional `CHROMIUM_PATH` points to a compatible installed executable. The default uses Playwright's managed browser.

**Listing 5.2** · `browser.py`

```python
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
```

**Expected output**

```
B7 | Queues
```

The page never navigates to a remote website. The context is offline and blocks service workers, which are background scripts associated with web applications. The browser receives the HTML directly. This keeps the exercise independent of changing catalogues, accounts and internet availability.

The native label wraps the search input. It supplies the accessible name “Book title”. The input type gives it a searchbox role. The button's visible text supplies its name. The status role identifies the result. None of these locators depends on the number of wrapper elements or their colour.

The model can propose a single reviewed action and title. In a larger controller, add each new action with its own argument model and verification rule. A generic “do whatever the page says” operation would undo that separation. The strict contract also makes impossible actions easy to test.

The browser closes inside a `finally` block. If a locator fails, Python still attempts cleanup. This matters when a worker handles many tasks. A process that survives every failed attempt can exhaust memory long before the model budget runs out.

### Step 3 · Examine a failed run

Imagine a designer changes the visible button label from “Search” to “Find books”. The searchbox still fills correctly. The button locator now waits until its deadline. A trace shows the new accessible name and the old expected name. This is a contract change between your adapter and the page.

Compare that with a second failure. The button still says “Search” and receives the click. The status becomes “B8 | Queues”. A longer timeout cannot repair the wrong identifier. Investigate the input, catalogue data and edition policy. The failing assertion protected you from a convincing result with the wrong identity.

A third failure happens when a modal dialog covers the button. The button is visible behind the dialog but cannot receive the click. Forcing the operation removes a useful signal. Identify the dialog and decide whether handling it belongs to the authorized task. If it requests a new permission, return that decision to the user.

These failures occur at different stages. The first concerns identification. The second concerns outcome. The third concerns actionability and consent. Recording only “browser failed” would make them indistinguishable.

### Step 4 · Compare a desktop path

Suppose the result opens in a native document reader. A browser locator can no longer inspect its toolbar. A desktop agent might observe an accessibility role for the title field or use a small screenshot. Before typing, it must establish which window has focus.

Focus is a moving target. A notification can appear, another window can open or the user can change applications. A keyboard command intended for a search box can reach an unrelated document. Run desktop work in an isolated session and check window identity before every consequential input.

Coordinates depend on the captured image, scaling and window position. A point halfway across a screenshot may refer to a different physical position after a display change. Re-observe after scrolling or resizing. Prefer named controls whenever available. Give the user a clear stop action that does not depend on the agent completing another step.

The evidence for a successful desktop task should still identify the book. A screenshot of an open reader proves only that some document opened. A title, edition identifier and relevant heading give a stronger basis. Where possible, compare those details with the source record from the catalogue.

### Step 5 · Read a reliability report

Consider 100 fictional runs of a four-step lookup. The title field was found in all 100. The button was usable in 98. Of those, 96 produced a result page. Of those, 93 showed the correct edition. The end-to-end success rate is 93 percent. Reporting 98 percent because the click worked hides five downstream failures.

Conditional rates help you choose where to invest. The last check failed in three of 96 result pages. A better edition filter may improve the task more than another locator retry. Preserve the stage counts and examples of the failure states.

For a rough calculation, suppose each of ten sequential operations succeeds with probability 0.98 given that all previous operations succeeded. The chance of completing the entire chain is about 0.817. That is roughly 82 successful runs per hundred. Shortening the chain can improve outcomes even when each individual step seems reliable.

Avoid multiplying unrelated averages from different test populations. A mobile layout, a slow connection and an old catalogue can create correlated failures. Measure the whole user task on representative cases. Use the stage breakdown to explain the observed result.

### Step 6 · Handle an empty result honestly

A catalogue can show the same blank panel in several states. A search may still be running. A request may have failed. A valid search may have found zero books. The user's account may also lack permission to view the results. A browser adapter that equates an empty panel with “book missing” collapses all four.

Suppose the page initially contains a status message reading “Loading”. At 500 milliseconds the heading appears, but the grid remains empty. At 800 milliseconds the status changes to “No matches for Queues”. That final message, tied to the submitted title, supplies stronger evidence than the earlier empty grid.

Now imagine the status changes to “Could not reach catalogue”. The interface has reached a terminal state, meaning it has finished this attempt. The task remains unresolved. The user needs a service-failure explanation. The adapter may retry under a read-only policy, provided the budget allows it.

A third page displays “Sign in to see this collection”. Additional clicks on Search will never solve the missing identity. Stop the automated path. If an authorized user chooses to sign in through the normal interface, begin again from a fresh observation. Keep credentials outside the model context.

The most reliable adapter recognises several named terminal states. It can return a verified match, an explicit empty result, a permission requirement, a service error or a timeout. Each outcome has its own evidence. The agent can then decide whether to answer, clarify or stop.

This approach also improves tests. A local fixture can simulate each status without accessing a real account. Keep the submitted query constant while changing the final state. A good adapter should report a different outcome for each case. If it always times out, it recognises only success and leaves the operator to infer every failure.

For a real site, document the evidence behind every state. A wording change may require a locator update. A new authentication screen may require a policy decision. Distinguishing those changes avoids giving an agent broader permissions merely because a page changed.

The offline listing deliberately implements only the success assertion. Treat its timeout as unresolved. An absence claim needs an explicit empty-state check, which belongs in a fuller catalogue adapter.

Checked: 15 December 2026. The [Playwright locator guide](https://playwright.dev/python/docs/locators), [actionability checks](https://playwright.dev/python/docs/actionability) and [browser contexts](https://playwright.dev/python/docs/api/class-browser) describe the APIs used in this lab.

## What goes wrong

### A harmless layout change breaks every search

The adapter follows a long structural selector through nested containers. Locate the labelled search field and named button instead. Keep layout assertions only when the layout itself is the subject of the test.

### Two matching controls cause a strictness error

The page has a search button in both the header and the catalogue. Scope your locator to the appropriate region. Selecting the first match merely hides the ambiguity until the layout changes.

### The screenshot shows the right button but a click misses

The window moved after capture or the page scrolled. Refresh the observation and confirm the active window. Prefer a semantic locator. Stop if the target can no longer be established reliably.

### A previous result creates a false success

The expected title was already visible before the new search. Verify a fresh response or results revision along with the title. Begin independent test cases with clean state.

## Interview corner

**When does a screenshot add useful evidence?**

It reveals visual conditions such as clipped text, overlapping controls and graphics without meaningful accessibility labels. Pair it with stable identifiers before acting on a particular record.

**Why can a click pass while the task fails?**

The browser can perform an action before the application finishes its work. The server may reject the request or return another edition. Verify a task-specific condition after the action.

**When would you prefer a documented API?**

When the user wants a data operation, the API permits it and it provides a stable contract. Use a browser when the experience itself matters or a permitted feature exists only there.

## Recap

- Define success with a visible or independently checkable outcome.
- Choose DOM, accessibility information or pixels for the question at hand.
- Reject stale or ambiguous decisions before acting.
- Wait for meaningful conditions and verify the correct record.
- Reconcile uncertain changes before any repeat attempt.

## Workbook pointer

Exercises: Workbook 7, Chapter 5.
