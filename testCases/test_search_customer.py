import time
import pytest

from utilities.custom_logger import LogGen
from utilities.read_properties import ReadConfig

from pageObjects.LoginPage import LoginPage
from pageObjects.AddCustomerPage import AddCustomerPage
from pageObjects.SearchCustomerPage import SearchCustomerPage


class Test_003_Search_Customer:
    login_url = ReadConfig.get_login_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()
    logger = LogGen.log_generator()  # logger

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_search_customer_by_email(self,setup):

        self.logger.info("************* Verifying Search Customer Page *****************")
        self.logger.info("************* Test_004_Search_Customer by Email ID *****************")  # First step should always be the testcase id because, the same will be displayed in the log file

        self.driver = setup
        self.driver.implicitly_wait(10)

        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.username)
        self.loginpage.enter_password(self.password)
        self.driver.maximize_window()
        self.loginpage.click_loginbutton()

        self.logger.info("************* Login is Successful *****************")
        self.logger.info("************* Navigating to 'Customers' search page *****************")

        self.add_customer = AddCustomerPage(self.driver)
        self.add_customer.click_customers()
        self.add_customer.click_customers_from_menu_options()

        self.logger.info("************* Searching 'Customer' by Email ID *****************")

        self.search_customer = SearchCustomerPage(self.driver)
        self.search_customer.enter_email_id("steve_gates@nopCommerce.com")
        self.search_customer.click_search_button()
        time.sleep(3)

        is_email_present = self.search_customer.search_customer_by_email("steve_gates@nopCommerce.com")

        if is_email_present == True:
            assert True
            self.logger.info("************* Test_004_Search_Customer by Email ID is Passed *****************")
            time.sleep(1)
            self.driver.close()

        else:
            self.logger.info("************* Test_004_Search_Customer by Email ID is Failed *****************")
            self.driver.save_screenshot(".\\Screenshots\\test_search_customer_by_email_id.png")
            self.driver.close()
            assert False

    @pytest.mark.regression
    def test_search_customer_by_name(self,setup):

        self.logger.info("************* Verifying Search Customer Page *****************")
        self.logger.info("************* Test_005_Search_Customer by Name *****************")  # First step should always be the testcase id because, the same will be displayed in the log file

        self.driver = setup
        self.driver.implicitly_wait(10)

        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.username)
        self.loginpage.enter_password(self.password)
        self.driver.maximize_window()
        self.loginpage.click_loginbutton()

        self.logger.info("************* Login is Successful *****************")
        self.logger.info("************* Navigating to 'Customers' search page *****************")

        self.add_customer = AddCustomerPage(self.driver)
        self.add_customer.click_customers()
        self.add_customer.click_customers_from_menu_options()

        self.logger.info("************* Searching 'Customer' by Name *****************")

        self.search_customer = SearchCustomerPage(self.driver)
        self.search_customer.enter_firstname("Steve")
        self.search_customer.enter_lastname("Gates")
        self.search_customer.click_search_button()
        time.sleep(3)

        is_name_present = self.search_customer.search_customer_by_name("Steve Gates")

        if is_name_present == True:
            assert True
            self.logger.info("************* Test_005_Search_Customer by Name is Passed *****************")
            time.sleep(1)
            self.driver.close()

        else:
            self.logger.info("************* Test_005_Search_Customer by Name is Failed *****************")
            self.driver.save_screenshot(".\\Screenshots\\test_search_customer_by_name.png")
            self.driver.close()
            assert False

    @pytest.mark.regression
    def test_search_customer_by_companyname(self, setup):

        self.logger.info("************* Verifying Search Customer Page *****************")
        self.logger.info("************* Test_006_Search_Customer by Company name *****************")  # First step should always be the testcase id because, the same will be displayed in the log file

        self.driver = setup
        self.driver.implicitly_wait(10)

        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.username)
        self.loginpage.enter_password(self.password)
        self.driver.maximize_window()
        self.loginpage.click_loginbutton()

        self.logger.info("************* Login is Successful *****************")
        self.logger.info("************* Navigating to 'Customers' search page *****************")

        self.add_customer = AddCustomerPage(self.driver)
        self.add_customer.click_customers()
        self.add_customer.click_customers_from_menu_options()

        self.logger.info("************* Searching 'Customer' by Company name *****************")

        self.search_customer = SearchCustomerPage(self.driver)
        self.search_customer.enter_company_name("iSoft")
        self.search_customer.click_search_button()
        time.sleep(4)

        is_company_name_present = self.search_customer.search_customer_by_company("iSoft")

        if is_company_name_present == True:
            assert True
            self.logger.info("************* Test_006_Search_Customer by Company name is Passed *****************")
            time.sleep(1)
            self.driver.close()

        else:
            self.logger.info("************* Test_006_Search_Customer by Company name is Failed *****************")
            self.driver.save_screenshot(".\\Screenshots\\test_search_customer_by_company_name.png")
            self.driver.close()
            assert False





















