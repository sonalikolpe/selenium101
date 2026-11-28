import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select


class TestSeleniumPython101:

    def setup_method(self):
        """
        Creates a Remote WebDriver session on LambdaTest.
        """

        username = os.getenv("LT_USERNAME")
        access_key = os.getenv("LT_ACCESS_KEY")

        if not username or not access_key:
            raise ValueError(
                "Please set LT_USERNAME and LT_ACCESS_KEY environment variables."
            )

        grid_url = (
            f"https://{username}:{access_key}"
            "@hub.lambdatest.com/wd/hub"
        )

        options = webdriver.ChromeOptions()

        options.browser_version = "113.0"

        options.set_capability(
            "LT:Options",
            {
                "platformName": "Windows 10",
                "project": "Selenium Python 101",
                "build": "TestMu AI Selenium Playground",
                "name": "Selenium Playground Assignment"
            }
        )

        self.driver = webdriver.Remote(
            command_executor=grid_url,
            options=options
        )

        self.driver.maximize_window()

    def test_main(self):

        driver = self.driver

        playground_url = (
            "https://www.lambdatest.com/selenium-playground"
        )

        # ==========================================================
        # TEST SCENARIO 1
        # Simple Form Demo
        # ==========================================================

        print("\n----- Test Scenario 1 -----")

        # Step 1: Open Selenium Playground
        driver.get(playground_url)

        # Step 2: Click Simple Form Demo
        # Locator 1: LINK_TEXT
        driver.find_element(
            By.LINK_TEXT,
            "Simple Form Demo"
        ).click()

        # Step 3: Validate URL
        current_url = driver.current_url

        if "simple-form-demo" in current_url:
            print("URL validation successful.")
        else:
            print("URL validation failed.")

        # Step 4: Create string variable
        message = "Welcome to LambdaTest"

        # Step 5: Enter message
        # Locator 2: ID
        text_box = driver.find_element(
            By.ID,
            "user-message"
        )

        text_box.send_keys(message)

        # Step 6: Click Get Checked Value
        # Locator 3: XPATH
        driver.find_element(
            By.XPATH,
            "//button[@id='showInput']"
        ).click()

        # Step 7: Validate displayed message
        message_label = driver.find_element(
            By.ID,
            "message"
        )

        displayed_message = message_label.text

        if displayed_message == message:
            print("Message validation successful.")
        else:
            print("Message validation failed.")
            print("Expected:", message)
            print("Actual:", displayed_message)

        # ==========================================================
        # TEST SCENARIO 2
        # Drag & Drop Sliders
        # ==========================================================

        print("\n----- Test Scenario 2 -----")

        # Step 1: Open Selenium Playground
        driver.get(playground_url)

        # Locator: LINK_TEXT
        driver.find_element(
            By.LINK_TEXT,
            "Drag & Drop Sliders"
        ).click()

        # Step 2: Find slider with default value 15
        # Locator: XPATH
        slider = driver.find_element(
            By.XPATH,
            "//input[@value='15']"
        )

        slider.click()
        slider.send_keys(Keys.HOME)
        for _ in range(94):
            slider.send_keys(Keys.ARROW_RIGHT)

        # Find displayed range value
        # Locator: ID
        range_value = driver.find_element(
            By.ID,
            "rangeSuccess"
        )

        # Depending on the element, displayed value may be stored
        # as text rather than the "value" attribute.
        value = range_value.get_attribute("value")

        if not value:
            value = range_value.text

        print("Slider value:", value)

        if value == "95":
            print("Slider validation successful.")
        else:
            print("Slider validation failed.")
            print("Expected: 95")
            print("Actual:", value)

        # ==========================================================
        # TEST SCENARIO 3
        # Input Form Submit
        # ==========================================================

        print("\n----- Test Scenario 3 -----")

        # Step 1: Open Selenium Playground
        driver.get(playground_url)

        # Locator: LINK_TEXT
        driver.find_element(
            By.LINK_TEXT,
            "Input Form Submit"
        ).click()

        # Step 2: Click Submit without entering information
        # Locator: XPATH
        driver.find_element(
            By.XPATH,
            "//button[text()='Submit']"
        ).click()

        # Step 3: Get browser validation message
        name_element = driver.find_element(
            By.XPATH,
            "//input[@id='name']"
        )

        error_message = name_element.get_attribute(
            "validationMessage"
        )

        print("Validation message:", error_message)

        if error_message == "Please fill out this field.":
            print("Error message validation successful.")
        else:
            print("Error message validation failed.")

        # ==========================================================
        # Step 4: Fill all form fields
        # ==========================================================

        # ID locator
        driver.find_element(
            By.ID,
            "name"
        ).send_keys("abc")

        # XPath locator
        driver.find_element(
            By.XPATH,
            "//input[@id='inputEmail4']"
        ).send_keys("abc@gmail.com")

        # XPath locator
        driver.find_element(
            By.XPATH,
            "//input[@id='inputPassword4']"
        ).send_keys("Abc@123")

        # ID locator
        driver.find_element(
            By.ID,
            "company"
        ).send_keys("abc")

        driver.find_element(
            By.ID,
            "websitename"
        ).send_keys("lambdatest")

        driver.find_element(
            By.ID,
            "inputCity"
        ).send_keys("pune")

        driver.find_element(
            By.ID,
            "inputAddress1"
        ).send_keys("abc")

        driver.find_element(
            By.ID,
            "inputAddress2"
        ).send_keys("abc")

        driver.find_element(
            By.ID,
            "inputState"
        ).send_keys("Maharashtra")

        driver.find_element(
            By.ID,
            "inputZip"
        ).send_keys("411057")

        # ==========================================================
        # Step 5: Select Country
        # ==========================================================

        # XPath locator
        country_element = driver.find_element(
            By.XPATH,
            "//select[@name='country']"
        )

        country_dropdown = Select(country_element)

        # Equivalent to Java selectByVisibleText()
        country_dropdown.select_by_visible_text(
            "United States"
        )

        # ==========================================================
        # Step 6: Submit the form
        # ==========================================================

        # Locator 4: CSS_SELECTOR
        driver.find_element(
            By.CSS_SELECTOR,
            "button[type='submit']"
        ).click()

        # Give the success message a moment to appear
        time.sleep(2)

        # ==========================================================
        # Step 7: Validate success message
        # ==========================================================

        success_message = driver.find_element(
            By.XPATH,
            "//p[contains(@class,'success-msg')]"
        )

        success_text = success_message.text

        expected_success_message = (
            "Thanks for contacting us, "
            "we will get back to you shortly."
        )

        print("Success message:", success_text)

        if success_text == expected_success_message:
            print("Success message validation successful.")
        else:
            print("Success message validation failed.")
            print("Expected:", expected_success_message)
            print("Actual:", success_text)

    def teardown_method(self):
        """
        Equivalent to closing the driver after the TestNG test.
        """

        if hasattr(self, "driver"):
            self.driver.quit()