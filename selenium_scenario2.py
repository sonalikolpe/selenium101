# --------------------------------------------------------------
# Test Scenario 2: Drag & Drop Slider
# --------------------------------------------------------------

def test_drag_drop_slider(page: Page):

    # Step 1: Open Selenium Playground
    page.goto(BASE_URL)

    # Text locator
    page.get_by_text(
        "Drag & Drop Sliders",
        exact=True
    ).click()

    # Verify correct page opened
    expect(page).to_have_url(
        lambda url: "drag-drop-range-sliders-demo" in url
    )

    # Step 2: Locate slider with default value 15
    # CSS attribute locator
    slider = page.locator(
        'input[type="range"][value="15"]'
    )

    expect(slider).to_be_visible()

    # Set slider value to 95
    slider.evaluate(
        """
        element => {
            element.value = '95';

            element.dispatchEvent(
                new Event('input', { bubbles: true })
            );

            element.dispatchEvent(
                new Event('change', { bubbles: true })
            );
        }
        """
    )

    # Validate actual slider value
    expect(slider).to_have_value("95")

    # Validate displayed range value
    # CSS ID locator
    range_value = page.locator("#rangeSuccess")

    expect(range_value).to_have_text("95")
