import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def create_driver(browser_name):
    lt_username = os.getenv("LT_USERNAME")
    lt_access_key = os.getenv("LT_ACCESS_KEY")

    if not lt_username or not lt_access_key:
        raise RuntimeError(
            "Set both LT_USERNAME and LT_ACCESS_KEY to run on LambdaTest."
        )

    options_class = {
        "chrome": ChromeOptions,
        "edge": EdgeOptions,
    }[browser_name]
    options = options_class()

    options.set_capability("platformName", "Windows 11")
    options.set_capability("browserVersion", "latest")
    options.set_capability(
        "LT:Options",
        {
            "username": lt_username,
            "accessKey": lt_access_key,
            "build": "Selenium Scenarios",
            "name": f"Simple Form Demo - {browser_name.title()}",
            "w3c": True,
        },
    )
    return webdriver.Remote(
        command_executor="https://hub.lambdatest.com/wd/hub",
        options=options,
    )


def run_scenario(driver):
    driver.get("https://www.testmuai.com/selenium-playground/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)
    simple_form_link = wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Simple Form Demo"))
    )
    simple_form_link.click()

    wait.until(EC.url_contains("simple-form-demo"))
    assert "simple-form-demo" in driver.current_url, (
        f"URL validation failed! Current URL: {driver.current_url}"
    )

    message = "Welcome to TestMu AI"
    message_box = wait.until(
        EC.visibility_of_element_located((By.ID, "user-message"))
    )
    message_box.clear()
    message_box.send_keys(message)

    get_checked_value_button = wait.until(
        EC.element_to_be_clickable((By.ID, "showInput"))
    )
    get_checked_value_button.click()

    result = wait.until(EC.visibility_of_element_located((By.ID, "message")))
    assert result.text == message, (
        f"Message mismatch! Expected '{message}', but got '{result.text}'"
    )
    print(f"Validation successful! Displayed message: {result.text}")


for browser in ("chrome", "edge"):
    driver = create_driver(browser)
    try:
        run_scenario(driver)
    finally:
        driver.quit()
