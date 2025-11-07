# import pytest
# from PythonProject.UrbanMoney.base.DriverClass import Driver
# from PythonProject.UrbanMoney.utility.CustomLogger import customLogger as cl
# from PythonProject.UrbanMoney.pages.LoginPage import LoginPage
#
#
# @pytest.fixture(scope="session", autouse=True)
# def setup(request):
#     driver_instance = Driver()
#     driver = driver_instance.getDriverMethod()
#     log = cl()
#     log.info("Launching App")
#
#     def teardown():
#         log.info("Quitting Driver after all tests")
#         driver.quit()
#
#     request.addfinalizer(teardown)
#     return driver, log
#
# @pytest.fixture(scope="function")
# def login_flow(setup):
#     """
#     Fixture that logs in before each test.
#     Returns driver and log so test can continue.
#     """
#     driver, log = setup
#     lp = LoginPage(driver)
#
#     # call your reusable login method
#     lp.login_with_valid_user("SDC1103", "sa", log)
#
#     return driver, log

import pytest
from PythonProject.UrbanMoney.base.DriverClass import Driver
from PythonProject.UrbanMoney.utility.CustomLogger import customLogger as cl
from PythonProject.UrbanMoney.pages.LoginPage import LoginPage


@pytest.fixture(scope="function")
def setup(request):
    """
    Launches the app before every test case and quits after test execution.
    """
    driver_instance = Driver()
    driver = driver_instance.getDriverMethod()
    log = cl()
    log.info("Launching App for a new test case")

    def teardown():
        log.info("Closing App after test case execution")
        driver.quit()

    request.addfinalizer(teardown)
    return driver, log


@pytest.fixture(scope="function")
def login_flow(setup):
    """
    Performs login before each test case.
    The app will automatically close after each test via setup teardown.
    """
    driver, log = setup
    lp = LoginPage(driver)

    # Perform login using reusable method
    lp.login_with_valid_user("SDC1103", "sa", log)
    log.info("Login successful for test case")

    return driver, log

