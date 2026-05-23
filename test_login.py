import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def browser():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_valid_login(browser):
    """
    Feature: Login pada halaman The Internet Herokuapp
    Scenario: TC-01 - Username Benar dan Password Benar

    Given  User berada di halaman login https://the-internet.herokuapp.com/login
    When   User memasukkan username "tomsmith" dan password "SuperSecretPassword!"
    And    User mengklik tombol Login
    Then   User diarahkan ke halaman Secure Area
    And    User melihat pesan sukses "You logged into a secure area!"
    """

    wait = WebDriverWait(browser, 10)

    # Given - buka halaman login
    browser.get("https://the-internet.herokuapp.com/login")

    # When - isi kredensial yang benar
    username_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
    password_input = browser.find_element(By.ID, "password")
    login_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")

    username_input.send_keys("tomsmith")
    password_input.send_keys("SuperSecretPassword!")

    # And - klik tombol login
    login_button.click()

    # Then - verifikasi pesan sukses dan URL
    flash_message = wait.until(EC.presence_of_element_located((By.ID, "flash"))).text
    browser.save_screenshot("valid_login.png")

    assert "You logged into a secure area!" in flash_message
    assert "secure" in browser.current_url


def test_invalid_login(browser):
    """
    Feature: Login pada halaman The Internet Herokuapp
    Scenario: TC-02 - Username Benar dan Password Salah

    Given  User berada di halaman login https://the-internet.herokuapp.com/login
    When   User memasukkan username "tomsmith" dan password yang salah "WrongPassword123"
    And    User mengklik tombol Login
    Then   User tetap berada di halaman login
    And    User melihat pesan error "Your password is invalid!"
    """

    wait = WebDriverWait(browser, 10)

    # Given - buka halaman login
    browser.get("https://the-internet.herokuapp.com/login")

    # When - isi username benar tapi password salah
    username_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
    password_input = browser.find_element(By.ID, "password")
    login_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")

    username_input.send_keys("tomsmith")
    password_input.send_keys("WrongPassword123")

    # And - klik tombol login
    login_button.click()

    # Then - verifikasi pesan error dan URL masih di login
    flash_message = wait.until(EC.presence_of_element_located((By.ID, "flash"))).text
    browser.save_screenshot("invalid_login.png")

    assert "Your password is invalid!" in flash_message
    assert "login" in browser.current_url
