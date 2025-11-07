import allure
from allure_commons.types import AttachmentType
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from PythonProject.EndToEndTest.utility.CustomLogger import customLogger as cl
from PythonProject.appium.Locators.find_element_by_method import element


class BasePage:
    log = cl()

    def __init__(self, driver):
        self.driver = driver

    def waitForElement(self, locatorValue, locatorType):
        locatorType = locatorType.lower()
        element = None
        wait = WebDriverWait(
            self.driver, 25, poll_frequency=1,
            ignored_exceptions=[ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException]
        )

        if locatorType == "id":
            element = wait.until(EC.element_to_be_clickable((AppiumBy.ID, locatorValue)))
        elif locatorType == "xpath":
            element = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, locatorValue)))
        elif locatorType == 'class':
            element = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, locatorValue)))
        elif locatorType == 'des':
            element = wait.until(EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().description("{locatorValue}")')
            ))
        elif locatorType == 'index':
            element = wait.until(EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().index({int(locatorValue)})')
            ))
        elif locatorType == 'text':
            element = wait.until(EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{locatorValue}")')
            ))
        else:
            self.log.info("Locator value " + locatorValue + " not found")

        return element

    def getElement(self, locatorValue, locatorType="id"):
        element = None
        try:
            locatorType = locatorType.lower()
            element = self.waitForElement(locatorValue, locatorType)
            self.log.info("element found with locator type:"+locatorType+ "and with locatorValue:"+locatorValue)
        except:
            element = self.waitForElement("element not found with locator type:"+locatorValue+ "and with locatorValue" +locatorType)
        return element

    def clickElement(self, locatorValue, locatorType="id"):
        element = None
        try:
            locatorType = locatorType.lower()
            element = self.waitForElement(locatorValue, locatorType)
            self.log.info("click on element with locator type:" + locatorType + "and with locatorValue:" + locatorValue)
        except:
            element = self.waitForElement(
            "Unable to click on element with locator type:" + locatorValue + "and with locatorValue" + locatorType)

