from selenium import webdriver
import pytest
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions


def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--headless", action="store_true")


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("browser")
    headless = request.config.getoption('headless')

    browser = None

    if browser_name == 'chrome':
        options = ChromeOptions()
        service = ChromeService(executable_path='/opt/homebrew/bin/chromedriver')
        if headless:
            options.add_argument("--headless")
        browser = webdriver.Chrome(options=options, service=service)
    elif browser_name == 'safari':
        browser = webdriver.Safari()
    elif browser_name == "ya":
        option = ChromeOptions()
        if headless:
            option.add_argument("--headless")
        option.binary_location = "path_to_browser_binary"
        service = ChromeService(
            executable_path="path_to_driver"
        )
        browser = webdriver.Chrome(service=service, options=option)
    else:
        raise ValueError('--browser allow chrome or safari')

    yield browser

    browser.quit()