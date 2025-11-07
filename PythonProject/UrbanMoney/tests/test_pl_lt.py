from PythonProject.UrbanMoney.pages.List_of_bank import ListOfBank
from PythonProject.UrbanMoney.pages.PL_LT import LT

def test_lt_clickable(login_flow):
    driver, log = login_flow
    lob = ListOfBank(driver)
    lt = LT(driver)

    lob.click_personal_loan()
    lt.click_bank_lt()

    log.info("Clicked on Personal Loan successfully")
    print("Personal Loan clicked successfully")

print("click")