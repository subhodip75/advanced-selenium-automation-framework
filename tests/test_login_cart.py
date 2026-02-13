import pandas as pd
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utilities.logger import get_logger


def get_test_data():
    data = pd.read_csv("testdata/login_data.csv")
    return data.values.tolist()


@pytest.mark.parametrize("username,password", get_test_data())
def test_login_and_add_to_cart(driver, username, password):

    logger = get_logger()
    logger.info("Test started")

    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.login(username, password)
    logger.info("Login successful")

    inventory.add_product_to_cart()
    logger.info("Product added")

    inventory.open_cart()
    logger.info("Cart opened")

    assert "cart" in driver.current_url