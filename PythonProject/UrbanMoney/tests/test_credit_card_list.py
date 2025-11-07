from time import time

from PythonProject.UrbanMoney.pages.CreditCardList import CreditCard
def test_credit_card_click(login_flow):
    driver, log = login_flow
    cc = CreditCard(driver)

    cc.click_credit_card()

    log.info("Clicked on Credit Card successfully")
#axis bank flipkart
def test_flipkard_cc(login_flow):
    driver, log = login_flow
    cc = CreditCard(driver)
    cc.click_credit_card()
    cc.click_axis_flipkard_cc()
    log.info("Clicked Apply Now for Flipkart Axis Bank Credit Card")
    cc.fill_flipkart_card_form(
        first_name="Anil",
        last_name="Divaker",
        mobile="9876543210",
        pan="ABCDE1234F",
        email="anil.divaker@example.com"

    )
    log.info("Filled Flipkart Axis Bank Credit Card application form successfully")

#
# def test_more_axis_cc(login_flow):
#     driver, log = login_flow
#     cc = CreditCard(driver)
#     cc.click_credit_card()
#     cc.click_more_axis_cc()
#     time(5)