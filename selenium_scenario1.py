from playwright.sync_api import Page, expect

BASE_URL = "https://www.testmuai.com/selenium-playground/"


# --------------------------------------------------------------
# Test Scenario 1: Simple Form Demo
# --------------------------------------------------------------

def test_simple_form_demo(page: Page):

    # Step 1: Open Selenium Playground
    page.goto(BASE_URL)

    # Step 2: Click "Simple Form Demo"
    # Locator Type 1: Text locator
    page.get_by_text("Simple Form Demo", exact=True).click()

    # Step 3: Verify URL contains "simple-form-demo"
    expect(page).to_have_url(lambda url: "simple-form-demo" in url)

    # Step 4: Create a variable for the message
    message = "Welcome to TestMu AI"

    # Step 5: Enter message
    # Locator Type 2: Placeholder locator
    message_box = page.get_by_placeholder(
        "Please enter your Message"
    )

    expect(message_box).to_be_visible()

    message_box.fill(message)

    # Step 6: Click "Get Checked Value"
    # Locator Type 3: Role locator
    page.get_by_role(
        "button",
        name="Get Checked Value"
    ).click()

    # Step 7: Validate displayed message
    # Locator Type 4: CSS ID locator
    result = page.locator("#message")

    expect(result).to_be_visible()
    expect(result).to_have_text(message)
