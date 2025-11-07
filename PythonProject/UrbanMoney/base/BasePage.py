# from appium.webdriver.common.appiumby import AppiumBy
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
# from selenium.webdriver.support.wait import WebDriverWait
# from PythonProject.UrbanMoney.utility.CustomLogger import customLogger as cl
# import time
#
#
# class BasePage:
#     log = cl()
#
#     def __init__(self, driver):
#         self.driver = driver
#
#     def waitForElement(self, locatorValue, locatorType):
#         locatorType = locatorType.lower()
#         wait = WebDriverWait(
#             self.driver, 25, poll_frequency=1,
#             ignored_exceptions=[ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException]
#         )
#
#         if locatorType == "id":
#             return wait.until(EC.element_to_be_clickable((AppiumBy.ID, locatorValue)))
#         elif locatorType == "xpath":
#             return wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, locatorValue)))
#         elif locatorType == 'class':
#             return wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, locatorValue)))
#         elif locatorType == 'des':
#             return wait.until(EC.element_to_be_clickable(
#                 (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().description("{locatorValue}")')
#             ))
#         elif locatorType == 'index':
#             return wait.until(EC.element_to_be_clickable(
#                 (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().index({int(locatorValue)})')
#             ))
#         elif locatorType == 'text':
#             return wait.until(EC.element_to_be_clickable(
#                 (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{locatorValue}")')
#             ))
#         else:
#             self.log.info(f"Locator type {locatorType} with value {locatorValue} not found")
#             return None
#
#     def getElement(self, locatorValue, locatorType="xpath"):
#         try:
#             element = self.waitForElement(locatorValue, locatorType)
#             self.log.info(f"Element found with locatorType: {locatorType}, locatorValue: {locatorValue}")
#             return element
#         except Exception as e:
#             self.log.info(f"Element not found with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
#             return None
#
#     def clickElement(self, locatorValue, locatorType="id"):
#         try:
#             element = self.waitForElement(locatorValue, locatorType)
#             element.click()
#             self.log.info(f"Clicked on element with locatorType: {locatorType}, locatorValue: {locatorValue}")
#         except Exception as e:
#             self.log.info(f"Unable to click on element with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
#
#     def sendText(self, text, locatorValue, locatorType="id"):
#         try:
#             locatorType = locatorType.lower()
#             element = self.waitForElement(locatorValue, locatorType)
#             element.click()  # ensure the field is focused
#             element.clear()  # clear old text if any
#             element.send_keys(text)
#             self.log.info(
#                 f"Sent text '{text}' on element with locatorType: {locatorType}, locatorValue: {locatorValue}")
#             return element
#         except Exception as e:
#             self.log.info(
#                 f"Unable to send text on element with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
#             return None
#
#     def isDisplayed(self, locatorValue, locatorType="id"):
#         try:
#             element = self.waitForElement(locatorValue, locatorType)
#             displayed = element.is_displayed()
#             self.log.info(f"Element with locatorType: {locatorType}, locatorValue: {locatorValue} is displayed: {displayed}")
#             return displayed
#         except Exception as e:
#             self.log.info(f"Element with locatorType: {locatorType}, locatorValue: {locatorValue} not displayed. Error: {str(e)}")
#             return False
#
#     def screenShot(self, screenshotName):
#         fileName = screenshotName + "_" + (time.strftime("%d_%m_%y_%H_%M_%S")) + ".png"
#         screenshotDirectory = "../screenshot/"
#         screenshotPath = screenshotDirectory + fileName
#         try:
#             self.driver.save_screenshot(screenshotPath)
#             self.log.info("Screenshot save to Path : " + screenshotPath)
#
#         except:
#             self.log.info("Unable to save Screenshot to the Path : " + screenshotPath)

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from PythonProject.UrbanMoney.utility.CustomLogger import customLogger as cl
import time


class BasePage:
    log = cl()

    def __init__(self, driver):
        self.driver = driver

    # ---------------- WAIT FOR ELEMENT ----------------
    def waitForElement(self, locatorValue, locatorType):
        locatorType = locatorType.lower()
        wait = WebDriverWait(
            self.driver, 25, poll_frequency=1,
            ignored_exceptions=[ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException]
        )

        try:
            if locatorType == "id":
                return wait.until(EC.element_to_be_clickable((AppiumBy.ID, locatorValue)))
            elif locatorType == "xpath":
                return wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, locatorValue)))
            elif locatorType == "class":
                return wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, locatorValue)))
            elif locatorType == "des":
                return wait.until(EC.element_to_be_clickable(
                    (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().description("{locatorValue}")')
                ))
            elif locatorType == "index":
                return wait.until(EC.element_to_be_clickable(
                    (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().index({int(locatorValue)})')
                ))
            elif locatorType == "text":
                return wait.until(EC.element_to_be_clickable(
                    (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{locatorValue}")')
                ))
            else:
                raise Exception(f"Invalid locator type: {locatorType}")
        except Exception as e:
            self.log.info(f"Element not found: {locatorValue}, locatorType: {locatorType}. Error: {str(e)}")
            raise Exception(f"Element not found: {locatorValue}, locatorType: {locatorType}. Error: {str(e)}")

    # ---------------- GET ELEMENT ----------------
    def getElement(self, locatorValue, locatorType="xpath"):
        try:
            element = self.waitForElement(locatorValue, locatorType)
            self.log.info(f"Element found with locatorType: {locatorType}, locatorValue: {locatorValue}")
            return element
        except Exception as e:
            self.log.info(f"Element not found with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
            return None

    # ---------------- CLICK ELEMENT ----------------
    def clickElement(self, locatorValue, locatorType="id", retries=2):
        """Try to click the element up to 'retries' times before failing."""
        attempt = 0
        while attempt < retries:
            try:
                element = self.waitForElement(locatorValue, locatorType)
                element.click()
                self.log.info(f"Clicked on element with locatorType: {locatorType}, locatorValue: {locatorValue}")
                return
            except Exception as e:
                attempt += 1
                self.log.info(f"Click attempt {attempt} failed for locatorValue: {locatorValue}. Error: {str(e)}")
                if attempt >= retries:
                    raise Exception(f"Failed to click element after {retries} attempts: {locatorValue}")

    # ---------------- SEND TEXT ----------------
    def sendText(self, text, locatorValue, locatorType="id"):
        try:
            element = self.waitForElement(locatorValue, locatorType)
            element.click()
            element.clear()
            element.send_keys(text)
            self.log.info(f"Sent text '{text}' on element with locatorType: {locatorType}, locatorValue: {locatorValue}")
            return element
        except Exception as e:
            self.log.info(f"Unable to send text '{text}' on element with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
            raise Exception(f"Failed to send text on element: {locatorValue}. Error: {str(e)}")

    # ---------------- IS ELEMENT DISPLAYED ----------------
    def isDisplayed(self, locatorValue, locatorType="id"):
        try:
            element = self.waitForElement(locatorValue, locatorType)
            displayed = element.is_displayed()
            self.log.info(f"Element with locatorType: {locatorType}, locatorValue: {locatorValue} is displayed: {displayed}")
            return displayed
        except Exception as e:
            self.log.info(f"Element with locatorType: {locatorType}, locatorValue: {locatorValue} not displayed. Error: {str(e)}")
            return False

    # ---------------- IS ELEMENT PRESENT (SAFE CHECK) ----------------
    def is_element_present(self, locatorValue, locatorType="xpath"):
        """Returns True if element exists in DOM and is visible."""
        try:
            element = self.driver.find_element(getattr(AppiumBy, locatorType.upper()), locatorValue)
            visible = element.is_displayed()
            self.log.info(f"Element is present with locatorType: {locatorType}, locatorValue: {locatorValue}, visible: {visible}")
            return visible
        except Exception as e:
            self.log.info(f"Element not present with locatorType: {locatorType}, locatorValue: {locatorValue}. Error: {str(e)}")
            return False

    # ---------------- SCREENSHOT ----------------
    def screenShot(self, screenshotName):
        fileName = screenshotName + "_" + (time.strftime("%d_%m_%y_%H_%M_%S")) + ".png"
        screenshotDirectory = "../screenshot/"
        screenshotPath = screenshotDirectory + fileName
        try:
            self.driver.save_screenshot(screenshotPath)
            self.log.info("Screenshot saved to path: " + screenshotPath)
        except Exception as e:
            self.log.info("Unable to save screenshot. Error: " + str(e))
