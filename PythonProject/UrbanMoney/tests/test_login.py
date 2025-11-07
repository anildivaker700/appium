from time import sleep

import pytest
from PythonProject.UrbanMoney.pages.LoginPage import LoginPage

#Case1. Check all the text box and button is there
def test_ui_elements(setup):
    driver, log = setup
    lp = LoginPage(driver)

    assert lp.isDisplayed(lp.USERNAME_FIELD, "xpath"), "Username field not visible"
    assert lp.isDisplayed(lp.PASSWORD_FIELD, "xpath"), "Password field not visible"
    assert lp.isDisplayed(lp.LOGIN_BUTTON, "xpath"), "Login button not visible"
    log.info("All UI elements are visible")

#Case2. Try to Login without username
def test_login_without_username(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.click_login()
    assert lp.is_username_error_displayed(), "Username error not displayed"
    log.info("Validation message displayed for missing username")

#Case3. Try to Login without password
def test_login_without_password(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.click_login()
    assert lp.is_password_error_displayed(), "Password error not displayed"
    log.info("Validation message displayed for missing password")

def test_login_with_invalid_credentials(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDCSDC")
    lp.enter_password("Password")
    lp.click_login()
    assert lp.is_password_error_displayed(), "Invalid credentials error not displayed"
    log.info("Validation message displayed for invalid credentials")

def test_login_with_valid_credentials(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    log.info("Login attempted with valid credentials")

def test_verify_popup(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()

    assert lp.get_popup_title_text() == "Allow Uat Urban Money to access your phone call logs?", \
        f"Popup text mismatch"

    log.info("Correct popup displayed")
    print("Popup verified successfully")

def test_click_allow_button(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()

    lp.click_allow()
    log.info("Clicked on Allow button")
    print("Popup handled by clicking Allow")

def test_click_not_allow_button(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    lp.click_not_allow()
    log.info("Clicked on Not Allow button")
    print("Popup handled by clicking Not Allow")

def test_next_verify_popup(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    lp.click_not_allow()

    assert lp.get_next_popup_title_text() == "Allow Uat Urban Money to make and manage phone calls?", \
        f"Popup text mismatch"

    log.info("Correct popup displayed")
    print("Popup verified successfully")

def test_next_allow_button(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    lp.click_not_allow()

    lp.click_next_allow()
    log.info("Clicked on Next Allow button")
    print("Popup handled by clicking Allow")

def test_next_dont_allow_button(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    lp.click_not_allow()

    lp.click_next_not_allow()
    log.info("Clicked on Next Allow button")
    print("Popup handled by clicking Allow")

def test_feedback_cancel(setup):
    driver, log = setup
    lp = LoginPage(driver)

    lp.enter_username("SDC1103")
    lp.enter_password("sa")
    lp.click_login()
    lp.click_not_allow()
    lp.click_next_allow()

    # Conditional feedback handling
    if lp.is_feedback_popup_displayed():
        lp.feedback_good()
        lp.feedback_submit()
        log.info("Feedback popup displayed — feedback submitted successfully")
        print("Feedback is good, given")
    else:
        log.info("Feedback popup not displayed — skipping feedback step")
        print("Feedback popup not displayed, skipping...")

sleep(5)

