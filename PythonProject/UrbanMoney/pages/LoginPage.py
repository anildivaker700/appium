from PythonProject.UrbanMoney.base.BasePage import BasePage

class LoginPage(BasePage):

    # Locators
    USERNAME_FIELD = "//android.widget.EditText[@hint='User Name']"
    PASSWORD_FIELD = "//android.widget.EditText[@hint='Password']"
    LOGIN_BUTTON = "//android.widget.Button[@content-desc='Proceed to Login']"

    # Error locators
    USERNAME_ERROR = "//android.view.View[@content-desc='Error: Enter code']"
    PASSWORD_ERROR = "//android.view.View[@content-desc='Invalid User']"

    # popup 1
    POPUP_TITLE = "//android.widget.TextView[@text='Allow Uat Urban Money to access your phone call logs?']"
    ALLOW_BUTTON = "//android.widget.Button[@text='Allow']"
    NOT_ALLOW_BUTTON = "//android.widget.Button[@text='Don’t allow']"

    # Popup 2
    NEXT_POPUP_TITLE = "//android.widget.TextView[contains(@text,'make and manage phone calls')]"
    NEXT_ALLOW_BUTTON = "//android.widget.Button[@text='Allow']"
    NEXT_NOT_ALLOW_BUTTON = "//android.widget.Button[@text='Don’t allow']"

    # Feedback Popup
    FEEDBACK_GOOD = "//android.widget.ImageView[@content-desc='Good']"
    FEEDBACK_SUBMIT = "//android.widget.Button[@content-desc='Submit']"

    def __init__(self, driver):
        super().__init__(driver)

    # Actions
    def enter_username(self, username):
        return self.sendText(username, self.USERNAME_FIELD, "xpath")

    def enter_password(self, password):
        return self.sendText(password, self.PASSWORD_FIELD, "xpath")

    def click_login(self):
        return self.clickElement(self.LOGIN_BUTTON, "xpath")

    def is_username_error_displayed(self):
        return self.isDisplayed(self.USERNAME_ERROR, "xpath")

    def is_password_error_displayed(self):
        return self.isDisplayed(self.PASSWORD_ERROR, "xpath")


    def is_popup_title_displayed(self):
        return self.isDisplayed(self.POPUP_TITLE, "xpath")

    def get_popup_title_text(self):
        element = self.getElement(self.POPUP_TITLE, "xpath")
        if element:
            return element.text
        return None

    def click_allow(self):
        return self.clickElement(self.ALLOW_BUTTON, "xpath")

    def click_not_allow(self):
        return self.clickElement(self.NOT_ALLOW_BUTTON, "xpath")

    def get_next_popup_title_text(self):
        element = self.getElement(self.NEXT_POPUP_TITLE, "xpath")
        if element:
            return element.text
        return None

    def click_next_allow(self):
        return self.clickElement(self.NEXT_ALLOW_BUTTON, "xpath")

    def click_next_not_allow(self):
        return self.clickElement(self.NEXT_NOT_ALLOW_BUTTON, "xpath")

    def feedback_submit(self):
        return self.clickElement(self.FEEDBACK_SUBMIT, "xpath")

    def feedback_good(self):
        return self.clickElement(self.FEEDBACK_GOOD, "xpath")

    def is_feedback_popup_displayed(self):
        return self.isDisplayed(self.FEEDBACK_GOOD, "xpath")


    def login_with_valid_user(self, username, password, log=None):
        """
        Performs full login flow including handling popups and feedback.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        self.click_allow()
        self.click_next_allow()

        if self.is_feedback_popup_displayed():
            self.feedback_good()
            self.feedback_submit()
            if log:
                log.info("Feedback submitted successfully")
        else:
            if log:
                log.info("Feedback popup not displayed, skipping...")
