from selenium.webdriver.common.by import By


class SearchCustomerPage:

    text_email_id = "SearchEmail"
    text_firstname_id = "SearchFirstName"
    text_lastname_id = "SearchLastName"
    text_Company_id = "SearchCompany"
    button_Search_id = "search-customers"

    # table_xpath = "//table[@id='customers-grid']"
    # table_search_results_xpath = ""   [P 56mins]

    rows_table_xpath = "//table[@id='customers-grid']//tbody/tr"
    columns_table_xpath = "//table[@id='customers-grid']//tbody/tr/td"

    def __init__(self, driver):
        self.driver = driver

    def enter_email_id(self, email):
        self.driver.find_element(By.ID, self.text_email_id).clear()
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)

    def enter_firstname(self, firstname):
        self.driver.find_element(By.ID, self.text_firstname_id).clear()
        self.driver.find_element(By.ID, self.text_firstname_id).send_keys(firstname)

    def enter_lastname(self, lastname):
        self.driver.find_element(By.ID, self.text_lastname_id).clear()
        self.driver.find_element(By.ID, self.text_lastname_id).send_keys(lastname)

    def enter_company_name(self, companyname):
        self.driver.find_element(By.ID, self.text_Company_id).clear()
        self.driver.find_element(By.ID, self.text_Company_id).send_keys(companyname)

    def click_search_button(self):
        self.driver.find_element(By.ID, self.button_Search_id).click()

    def get_rows_of_results_table(self):
        return len(self.driver.find_elements(By.XPATH, self.rows_table_xpath))

    def get_columns_of_results_table(self):
        return len(self.driver.find_elements(By.XPATH, self.columns_table_xpath))

    def search_customer_by_email(self, email):
        email_present_flag = False
        for r in range(1, self.get_rows_of_results_table() + 1):
            customer_email = self.driver.find_element(By.XPATH, "//table[@id='customers-grid']//tbody/tr["+str(r)+"]/td[2]").text

            if customer_email == email:
                email_present_flag = True
                break
        return email_present_flag

    def search_customer_by_name(self, name):
        name_present_flag = False
        for r in range(1, self.get_rows_of_results_table() + 1):
            customer_name = self.driver.find_element(By.XPATH, "//table[@id='customers-grid']//tbody/tr["+str(r)+"]/td[3]").text

            if customer_name == name:
                name_present_flag = True
                break
        return name_present_flag

    def search_customer_by_company(self, company_name):
        company_name_present_flag = False
        for r in range(1, self.get_rows_of_results_table() + 1):
            customer_company_name = self.driver.find_element(By.XPATH, "//table[@id='customers-grid']//tbody/tr[" + str(
                r) + "]/td[5]").text

            if customer_company_name == company_name:
                company_name_present_flag = True
                break
        return company_name_present_flag

















