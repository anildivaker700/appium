from PythonProject.UrbanMoney.base.BasePage import BasePage

class LT(BasePage):
    PERSONAL_LOAN = "//android.widget.Button[@content-desc='Apply Now'])[1]"

    def click_bank_lt(self):
        return self.clickElement(self.PERSONAL_LOAN, "xpath")

