from appium import webdriver
from appium.options.android import UiAutomator2Options


class Driver:
    def getDriverMethod(self):
        desired_caps = dict(
            platformName="Android",
            appPackage='com.code2lead.kwad',
            appActivity='com.code2lead.kwad.MainActivity',
            app='/Users/sy-user/Downloads/Android_Demo_App.apk',
            automationName='UiAutomator2',
            uuid='13964627280007G'
        )

        capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
        driver = webdriver.Remote('http://127.0.0.1:4723', options=capabilities_option)
        return driver