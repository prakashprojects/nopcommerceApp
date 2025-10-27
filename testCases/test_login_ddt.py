import time
import pytest
from selenium.webdriver.common.by import By

from pageObjects.LoginPage import LoginPage
from utilities.read_properties import ReadConfig
from utilities.custom_logger import LogGen        #importing logger
from utilities import excel_utils

class Test_002_Login_DDT:

    login_url = ReadConfig.get_login_url()
    logger = LogGen.log_generator()       #logger
    path = ".//TestData//LoginData.xlsx"

    status_list = []   #List to track execution of every set of test data for the testcase execution

    @pytest.mark.regression
    def test_valid_login_ddt(self,setup):

        self.logger.info("************* Verifying Test_002_Login_DDT *****************")  # logger
        self.driver = setup
        # self.driver.implicitly_wait(10)
        # self.driver.get(self.login_url)

        # sanity check: make sure we're on the login page
        # assert "login" in self.driver.current_url.lower()

        self.loginpage = LoginPage(self.driver)

        self.rows = excel_utils.get_row_count(self.path,"Sheet1")
        print("number of rows in excel sheet are: ", self.rows)

        for r in range(2, self.rows+1):

            # *** CRUCIAL: CLEAR COOKIES FOR A CLEAN SESSION ***
            self.driver.delete_all_cookies()   # <--- THIS LINE IS KEY

            # *** ADD THIS LINE FOR CLEAN NAVIGATION ***
            # This ensures a fresh page for every login attempt
            self.driver.get(self.login_url)

            # <<< CALL THE NEW METHOD HERE for immediate visual cleanup >>>
            self.loginpage.clear_login_fields()

            self.username = excel_utils.read_data(self.path,"Sheet1", r,1)
            self.password = excel_utils.read_data(self.path, "Sheet1", r, 2)
            self.expected_login = excel_utils.read_data(self.path, "Sheet1", r, 3)

            # <<< CRITICAL DEBUG STEP: ADD THESE PRINT STATEMENTS >>>
            print(f"--- Iteration {r} ---")
            print(f"Read Username: {self.username}")
            print(f"Read Password: {self.password}")

            # --- Now perform login steps ---
            self.loginpage.enter_username(self.username)
            self.loginpage.enter_password(self.password)
            self.loginpage.click_loginbutton()

            time.sleep(5)

            actual_title = self.driver.title
            expected_title = "Dashboard / nopCommerce administration"

            if actual_title == expected_title:

                # if self.expected_login == "Yes":
                #     self.logger.info("This set of test data credentials has passed")
                #     self.status_list.append("Pass")
                #     self.loginpage.click_logout()

                if self.expected_login == "Yes":
                    self.logger.info(f"Test Data Set {r}: Login passed. Proceeding to Logout.")
                    self.status_list.append("Pass")

                    # *** Perform Logout ***
                    self.loginpage.click_logout()

                    # *** CRUCIAL CHECK: Verify Logout Redirect ***
                    # The login URL should be visible, or the title should indicate logout.
                    current_url = self.driver.current_url
                    if "login" not in current_url.lower():
                        # If still not on the login page, force the navigation and log the issue
                        self.logger.error(f"Test Data Set {r}: Logout failed to redirect. Current URL: {current_url}")
                        # The next iteration's self.driver.get(self.login_url) should now work.


                elif self.expected_login == "No":
                    self.logger.info("This set of test data has failed")
                    self.status_list.append("Fail")
                    self.loginpage.click_logout()

            elif actual_title != expected_title:

                if self.expected_login == "Yes":
                    self.logger.info("Test data is Failed")
                    self.status_list.append("Fail")

                elif self.expected_login == "No":
                    self.logger.info("Test data is Passed")
                    self.status_list.append("Pass")

                    # CRITICAL FIX: Add a small, targeted delay to let the autofill occur.
                    time.sleep(0.5)

                    # <<< EXACT LOCATION FOR THE VISUAL FIX >>>
                    # This clears the fields immediately after the test confirms the error message,
                    # preventing the browser's persistent autofill from showing the 'admin' data.
                    self.loginpage.clear_login_fields()


        print("Status List is: ", self.status_list)

        if "Fail" in self.status_list:
            self.logger.info("Test Valid Login DDT Testing is Failed")
            self.driver.close()
            assert False
        else:
            self.logger.info("Test Valid Login DDT Testing is Passed")
            self.driver.close()
            assert True

        self.logger.info("********** End of Login DDT Testing **********")
        self.logger.info("********** Completed Test_002_Login_DDT **********")