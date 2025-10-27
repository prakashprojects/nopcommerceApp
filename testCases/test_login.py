import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from pageObjects.LoginPage import LoginPage
from utilities.read_properties import ReadConfig
from utilities.custom_logger import LogGen        #importing logger

class Test_001_Login:

    login_url = ReadConfig.get_login_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()
    invalid_username = ReadConfig.get_invalid_username()

    logger = LogGen.log_generator()       #logger

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_title_verification(self,setup):

        self.logger.info("************* TEST_001_Login *****************") #First step should always be the testcase id because, the same will be displayed in the log file
        self.logger.info("************* Verifying Home Page Title *****************")
        self.driver = setup
        self.driver.get(self.login_url)
        actual_title = self.driver.title
        expected_title = "nopCommerce demo store. Login"

        if actual_title == expected_title:
            assert True
            self.driver.close()
            self.logger.info("************* Home Page Title test is passed *****************")  #logger
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_title_verification.png")
            self.driver.close()
            self.logger.error("************* Home Page Title test is failed *****************")  # logger
            assert False

    @pytest.mark.regression
    def test_valid_login(self,setup):

        self.logger.info("************* Verifying Login test *****************")  # logger
        self.driver = setup
        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.username)
        self.loginpage.enter_password(self.password)
        self.loginpage.click_loginbutton()

        actual_dashboard_text = self.driver.find_element(By.XPATH,"//div[@class ='content-header']/h1").text

        if actual_dashboard_text == "Dashboard":
            assert True
            self.logger.info("************* Login test is passed *****************")  # logger
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_valid_login.png")
            self.driver.close()
            self.logger.error("************* Login test is failed *****************")  # logger
            assert False


    def test_invalid_login(self,setup):
        self.driver = setup
        self.driver.get(self.login_url)
        self.loginpage = LoginPage(self.driver)
        self.loginpage.enter_username(self.invalid_username)
        self.loginpage.enter_password(self.password)
        self.loginpage.click_loginbutton()

        error_message = self.driver.find_element(By.XPATH,"//li").text

        if error_message == "No customer account found":
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_invalid_login.png")
            self.driver.close()
            assert False