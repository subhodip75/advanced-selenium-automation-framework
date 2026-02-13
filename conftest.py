import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utilities.config import BASE_URL, HEADLESS
import os


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless")

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(BASE_URL)
    yield driver
    driver.quit()


# Screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        os.makedirs("reports", exist_ok=True)
        driver = item.funcargs['driver']
        driver.save_screenshot(f"reports/{item.name}.png")