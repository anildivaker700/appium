from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time
import pytest
@pytest.mark.flaky(reruns=5) #because of this test case will run 5 time and it will fail because i pass wrong ID
def test_runAppiumTest():
    desired_caps = dict(
        platformName='Android',
        deviceName='Vivo I2202',
        udid='13964627280007G',
        appPackage='com.code2lead.kwad',
        appActivity='com.code2lead.kwad.MainActivity',
        automationName='UiAutomator2',
        app='/Users/sy-user/Downloads/Android_Demo_App.apk'
    )

    capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
    driver = webdriver.Remote('http://127.0.0.1:4723', options=capabilities_option)
    driver.find_element(AppiumBy.ID, "com.code2lead.kwad:id/EnterValuess").click() #this is wrong ID
