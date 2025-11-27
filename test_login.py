import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from sender_stand_request import LoginPage
import data


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_exitoso(driver):
    login_page = LoginPage(driver)
    login_page.login(data.VALID_USERNAME, data.VALID_PASSWORD)

    assert "inventory.html" in login_page.get_current_url()


def test_login_fallido_password_incorrecta(driver):
    login_page = LoginPage(driver)
    login_page.login(data.VALID_USERNAME, data.INVALID_PASSWORD)

    assert login_page.get_error_message() == data.ERROR_INVALID_CREDENTIALS


def test_validacion_username_requerido(driver):
    login_page = LoginPage(driver)
    login_page.login("", data.VALID_PASSWORD)

    assert login_page.get_error_message() == data.ERROR_USERNAME_REQUIRED


def test_validacion_password_requerido(driver):
    login_page = LoginPage(driver)
    login_page.login(data.VALID_USERNAME, "")

    assert login_page.get_error_message() == data.ERROR_PASSWORD_REQUIRED
