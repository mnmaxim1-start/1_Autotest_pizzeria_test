import pytest
import logging
from selenium.webdriver import Chrome
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions


@pytest.fixture(scope='class')
def selenium(pytestconfig):
    options = ChromeOptions()
    browser_name = pytestconfig.getini('browser_name')
    logging.info(f'Prepare {browser_name} browser...')
    if pytestconfig.getini("headless") == "True" and browser_name == "chrome":
        options.add_argument("--headless")
    driver = Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()
