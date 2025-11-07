from PythonProject.UrbanMoney.base.BasePage import BasePage

class CreditCard(BasePage):
    CREDIT_CARD = "//android.widget.ImageView[@content-desc='Credit\nCard']"
    FLIPKART_AXIS_CC = "//android.widget.Button[@content-desc='Apply Now'][1]"
    MORE_AXIS_CC = "//android.view.View[contains(@content-desc,'More Cards from Axis Credit Card')]"

    # Form fields after clicking Apply Now
    FIRST_NAME = "//android.view.View[@content-desc='First Name *']/following-sibling::android.widget.EditText"
    LAST_NAME = "//android.view.View[@content-desc='Last Name *']/following-sibling::android.widget.EditText"
    MOBILE = "//android.view.View[@content-desc='Mobile *']/following-sibling::android.widget.EditText"
    PAN = "//android.view.View[@content-desc='PAN (optional)']/following-sibling::android.widget.EditText"
    EMAIL = "//android.view.View[@content-desc='Email *']/following-sibling::android.widget.EditText"
    APPLY_BUTTON = "//android.widget.Button[@content-desc='Apply']"



    def click_credit_card(self):
        return self.clickElement(self.CREDIT_CARD, "xpath")

    def click_axis_flipkard_cc(self):
        return self.clickElement(self.FLIPKART_AXIS_CC, "xpath")

    def click_more_axis_cc(self):
        return self.clickElement(self.MORE_AXIS_CC, "xpath")

    def is_element_present(self, locator, locator_type="xpath"):
        """Check if an element is present in the DOM"""
        element = self.getElement(locator, locator_type)
        return element is not None

    def fill_flipkart_card_form(self, first_name, last_name, mobile, pan, email):
        self.sendText(first_name, self.FIRST_NAME, "xpath")
        self.sendText(last_name, self.LAST_NAME, "xpath")
        self.sendText(mobile, self.MOBILE, "xpath")
        self.sendText(pan, self.PAN, "xpath")
        self.sendText(email, self.EMAIL, "xpath")
        print("✅ Form fields filled successfully.")
        self.clickElement(self.APPLY_BUTTON, "xpath")
        print("Clicked on Apply button.")


