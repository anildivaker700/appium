from PythonProject.UrbanMoney.base.BasePage import BasePage

class ListOfBank(BasePage):
    PERSONAL_LOAN = "//android.widget.ImageView[@content-desc='Personal\nLoan']"

    def click_personal_loan(self):
        return self.clickElement(self.PERSONAL_LOAN, "xpath")
