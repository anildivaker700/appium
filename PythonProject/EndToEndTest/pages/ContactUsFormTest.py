from time import time

from PythonProject.EndToEndTest.base.DriverClass import Driver
from PythonProject.EndToEndTest.utility.CustomLogger import customLogger as cl
from PythonProject.EndToEndTest.base.BasePage import BasePage

driver1 = Driver()
log = cl()
driver = driver1.getDriverMethod()
log.info("launching app")
bp = BasePage(driver)
time(2)
# ele=bp.waitForElement("com.code2lead.kwad:id/ContactUs","id")
# ele.click()
bp.clickElement("com.code2lead.kwad:id/ContactUs","id")
time(2)
print("done")