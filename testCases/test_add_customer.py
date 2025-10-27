import random
import string
import time

import pytest
from selenium.webdriver.common.by import By

from pageObjects.AddCustomerPage import AddCustomerPage
from pageObjects.LoginPage import LoginPage
from utilities.custom_logger import LogGen
from utilities.read_properties import ReadConfig


class Test_003_Add_New_Customer:
    login_url = ReadConfig.get_login_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()
    logger = LogGen.log_generator()  # logger

    @pytest.mark.sanity
    def test_add_new_customer(self,setup):

        self.logger.info("************* Test_003_Add_New_Customer *****************")  # First step should always be the testcase id because, the same will be displayed in the log file
        self.logger.info("************* Verifying Add New Customer Page *****************")

        self.driver = setup
        self.driver.implicitly_wait(10)   #Not sure why such a long wait is required

        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.username)
        self.loginpage.enter_password(self.password)
        self.driver.maximize_window()
        self.loginpage.click_loginbutton()

        self.logger.info("************* Login is completed *****************")

        self.logger.info("************* Starting 'Add Customer' Test *****************")

        self.add_customer = AddCustomerPage(self.driver)
        self.add_customer.click_customers()
        self.add_customer.click_customers_from_menu_options()
        self.add_customer.click_add_new()
        self.logger.info("************* Providing 'New Customer' info started *****************")

        email = generate_random_email()

        self.add_customer.enter_email_id(email)
        self.add_customer.enter_password("Test@123")
        self.add_customer.enter_firstname("Harry")
        self.add_customer.enter_lastname("Maguire")
        self.add_customer.select_gender("Male")
        self.add_customer.enter_company_name("MyCompany")
        self.add_customer.select_tax_exempt()
        self.add_customer.select_newsletter("nopCommerce admin demo store")
        self.logger.info("************* nopCommerce admin demo store is selected *****************")

        self.add_customer.select_customer_role("Guests")
        self.add_customer.select_manager_of_vendor("Vendor 1")
        self.add_customer.enter_admin_comments("Test admin comment")
        self.add_customer.click_save_button()

        time.sleep(2)

        #test case validation OS success message in body text

        customer_addition_success_text = "The new customer has been added successfully."
        # success_text = self.driver.find_element(By.XPATH, "//div[@class='content-wrapper']/div[1]").text
        success_text = self.driver.find_element(By.XPATH, "//div[@class='alert alert-success alert-dismissable']").text

        self.logger.info(f"Actual success message: {success_text}")

        if customer_addition_success_text in success_text:
            assert True
            self.logger.info("************* Test_003_Add_New_Customer testcase is Passed *****************")
            time.sleep(2)
            self.driver.close()

        else:
            self.logger.info("************* Test_003_Add_New_Customer testcase is Failed *****************")
            self.driver.save_screenshot(".\\Screenshots\\test_add_new_customer.png")
            time.sleep(2)
            self.driver.close()
            assert False


def generate_random_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))    #will create 8 characters username
    domain = random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'example.com'])  #choose from provided domains
    return f'{username}@{domain}'





