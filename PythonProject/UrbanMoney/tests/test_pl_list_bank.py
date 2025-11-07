from PythonProject.UrbanMoney.pages.LoginPage import LoginPage
from PythonProject.UrbanMoney.pages.List_of_bank import ListOfBank
import time
def test_personal_loan_clickable(login_flow):
    driver, log = login_flow
    lob = ListOfBank(driver)

    lob.click_personal_loan()

    log.info("Clicked on Personal Loan successfully")
    print("Personal Loan clicked successfully")

