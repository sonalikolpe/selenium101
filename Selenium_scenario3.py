# --------------------------------------------------------------
# Test Scenario 3: Input Form Submit
# --------------------------------------------------------------

def test_input_form_submit(page: Page):

    # Step 1: Open Selenium Playground
    page.goto(BASE_URL)

    # Text locator
    page.get_by_text(
        "Input Form Submit",
        exact=True
    ).click()

    expect(page).to_have_url(
        lambda url: "input-form-demo" in url
    )

    # Step 2: Click Submit without entering information
    # Role locator
    submit_button = page.get_by_role(
        "button",
        name="Submit"
    )

    submit_button.click()

    # Step 3: Validate "Please fill in this field."
    # CSS attribute locator
    name_field = page.locator(
        'input[name="name"]'
    )

    validation_message = name_field.evaluate(
        "element => element.validationMessage"
    )

    assert validation_message == "Please fill in this field."

    # Step 4: Fill Name
    name_field.fill("Sonali Kolpe")

    # Label locator
    page.get_by_label("Email").fill(
        "sonali@test.com"
    )

    # CSS attribute locator
    page.locator(
        'input[name="password"]'
    ).fill("Test@12345")

    # CSS ID locator
    page.locator("#company").fill(
        "Test Company"
    )

    # Placeholder locator
    page.get_by_placeholder(
        "Website"
    ).fill(
        "https://example.com"
    )

    # Step 5: Select United States using visible text
    country = page.locator(
        'select[name="country"]'
    )

    country.select_option(
        label="United States"
    )

    # Validate selected country
    expect(country).to_have_value("US")

    # Step 6: Fill remaining fields
    page.locator(
        'input[name="city"]'
    ).fill("Pune")

    page.locator(
        'input[name="address_line1"]'
    ).fill("Hinjawadi Phase 1")

    page.locator(
        'input[name="address_line2"]'
    ).fill("Pune")

    page.locator(
        'input[name="state"]'
    ).fill("Maharashtra")

    page.locator(
        'input[name="zip"]'
    ).fill("411057")

    # Submit completed form
    submit_button.click()

    # Step 7: Validate success message
    # Text locator
    success_message = page.get_by_text(
        "Thanks for contacting us, we will get back to you shortly.",
        exact=True
    )

    expect(success_message).to_be_visible()
