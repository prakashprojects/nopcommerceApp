import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains

class AddCustomerPage:
    #Locators identified on 'Add a New Customer Page'

    link_customer_menu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"
    link_customer_submenu_option_xpath = "//li[@class='nav-item']//p[normalize-space(text())='Customers']"

    link_add_new_xpath = "//a[@class='btn btn-primary']"

    # text_email_id = "//input[@id='Email']"
    text_email_id = "Email"

    # text_password_id = "//input[@id='Password']"
    text_password_id = "Password"

    # text_firstname_id = "//input[@id='FirstName']"
    text_firstname_id = "FirstName"

    # text_lastname_id = "//input[@id='LastName']"
    text_lastname_id = "LastName"

    # radio_gender_male_id = "//input[@id='Gender_Male']"
    radio_gender_male_id = "Gender_Male"

    # radio_gender_female_id = "//input[@id='Gender_Female']"
    radio_gender_female_id = "Gender_Female"

    # text_company_name_id = "//input[@id='Company']"
    text_company_name_id = "Company"

    # checkbox_tax_exempt_id = "//input[@id='IsTaxExempt']"
    checkbox_tax_exempt_id = "IsTaxExempt"

    # list_newsletter_xpath = "//input[@class='select2-search__field']"
    #
    # text_customer_roles_xpath = "//select[@id='SelectedCustomerRoleIds']/following-sibling::span"

    list_newsletter_customer_role_xpath = "//input[@class='select2-search__field']"       #It gives 2 elements: newsletter and customer role identified by same locator

    list_item_customer_role_administrators_xpath = "//ul[@id='select2-SelectedCustomerRoleIds-results']/li[text()='Administrators']"
    list_item_customer_role_forum_moderators_xpath = "//ul[@id='select2-SelectedCustomerRoleIds-results']/li[text()='Forum Moderators']"
    list_item_customer_role_registered_xpath = "//ul[@id='select2-SelectedCustomerRoleIds-results']/li[text()='Registered']"
    list_item_customer_role_guests_xpath = "//ul[@id='select2-SelectedCustomerRoleIds-results']/li[contains(text(),'Guests')]"
    list_item_customer_role_vendors_xpath = "//ul[@id='select2-SelectedCustomerRoleIds-results']/li[text()='Vendors']"

    # dropdown_manager_of_vendor_id = "//*[@id='VendorId']"
    dropdown_manager_of_vendor_id = "VendorId"

    checkbox_active_id = "//input[@id='Active']"
    checkbox_change_password_xpath = "//input[@id='MustChangePassword']"

    # text_enter_admin_comments_id = "//textarea[@id='AdminComment']"
    text_enter_admin_comments_id = "AdminComment"

    button_save_xpath = "//button[@name='save']"
    button_save_and_continue_edit_xpath = "//button[@name='save-continue']"


    def __init__(self,driver):
        self.driver = driver

    def click_customers(self):
        self.driver.find_element(By.XPATH,self.link_customer_menu_xpath).click()

    def click_customers_from_menu_options(self):
        self.driver.find_element(By.XPATH,self.link_customer_submenu_option_xpath).click()

    def click_add_new(self):
        self.driver.find_element(By.XPATH, self.link_add_new_xpath).click()

    def enter_email_id(self,email):
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.ID, self.text_password_id).send_keys(password)

    def enter_firstname(self,firstname):
        self.driver.find_element(By.ID, self.text_firstname_id).send_keys(firstname)

    def enter_lastname(self,lastname):
        self.driver.find_element(By.ID, self.text_lastname_id).send_keys(lastname)

    def select_gender(self,gender):
        if gender == "Male":
            self.driver.find_element(By.ID, self.radio_gender_male_id).click()
        elif gender == "Female":
            self.driver.find_element(By.ID, self.radio_gender_female_id).click()
        else:
            self.driver.find_element(By.ID, self.radio_gender_female_id).click()

    def enter_company_name(self,companyname):
        self.driver.find_element(By.ID, self.text_company_name_id).send_keys(companyname)

    def select_tax_exempt(self):
        self.driver.find_element(By.ID, self.checkbox_tax_exempt_id).click()

    def select_newsletter(self,value):

        elements = self.driver.find_elements(By.XPATH, self.list_newsletter_customer_role_xpath)
        newsletter_field = elements[0]
        newsletter_field.click()
        time.sleep(3)

        if value == "nopCommerce admin demo store":
            self.driver.find_element(By.XPATH,"//li[contains(text(),'nopCommerce admin demo store')]").click()

        elif value == "Test store":
            self.driver.find_element(By.XPATH, "//li[contains(text(),'Test store')]").click()

        else:
            self.driver.find_element(By.XPATH, "//li[contains(text(),'nopCommerce admin demo store')]").click()

        # Close the newsletter dropdown overlay
        self.driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(1)

        # Explicit wait for the list options box to disappear (FAST CHECK)
        wait = WebDriverWait(self.driver, 10)
        newsletter_listbox_xpath = "//ul[@role='listbox']"
        try:
            # Wait for the element to become INVISIBLE
            wait.until(EC.invisibility_of_element_located((By.XPATH, newsletter_listbox_xpath)))
        except Exception:
            pass

            # Minimal buffer before the next function call begins
        time.sleep(0.5)

    from selenium.webdriver.common.action_chains import ActionChains
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    import time
    # Keep time import only for required minimal buffers (like after a close action)

    # ... (inside AddCustomerPage class) ...

    from selenium.webdriver.common.action_chains import ActionChains
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    # time is only used for the final necessary small buffer
    import time

    # ... (inside AddCustomerPage class) ...

    def select_customer_role(self, role):
        # Use a single WebDriverWait instance
        wait = WebDriverWait(self.driver, 10)

        # Get the Customer Roles input field (Element 1)
        elements = self.driver.find_elements(By.XPATH, self.list_newsletter_customer_role_xpath)
        customer_roles_field = elements[1]

        # 1. Open the dropdown input field INSTANTLY
        wait.until(EC.element_to_be_clickable(customer_roles_field)).click()
        # Note: No time.sleep() needed here!

        # --- STEP 2: Quick Removal of 'Registered' (if selecting Guests) ---
        if role == 'Guests':
            try:
                # XPath for the remove icon on the 'Registered' role
                remove_registered_xpath = "//li[@title='Registered']/span[@class='select2-selection__choice__remove']"

                # Wait for the remove icon to be clickable, then click it
                wait.until(EC.element_to_be_clickable((By.XPATH, remove_registered_xpath))).click()

                # Re-open the list immediately after removal, waiting for it to be clickable
                wait.until(EC.element_to_be_clickable(customer_roles_field)).click()

            except Exception:
                # If 'Registered' wasn't there, we proceed without error
                pass

                # --- STEP 3: Determine the XPath of the desired role ---
        if role == 'Registered':
            listitem_xpath = self.list_item_customer_role_registered_xpath
        elif role == 'Administrators':
            listitem_xpath = self.list_item_customer_role_administrators_xpath
        elif role == 'Guests':
            listitem_xpath = self.list_item_customer_role_guests_xpath
        elif role == 'Vendors':
            listitem_xpath = self.list_item_customer_role_vendors_xpath
        else:
            listitem_xpath = self.list_item_customer_role_guests_xpath

        # --- STEP 4: Fastest Possible Selection (ActionChains) ---

        # 1. Wait for the list item to be fully clickable
        listitem_clickable = wait.until(EC.element_to_be_clickable((By.XPATH, listitem_xpath)))

        # 2. Use ActionChains for guaranteed click registration
        ActionChains(self.driver).move_to_element(listitem_clickable).click().perform()

        # Note: No time.sleep() needed here!

        # --- STEP 5: Quick Closure ---

        # Click body to close the list
        self.driver.find_element(By.TAG_NAME, "body").click()

        # Minimal buffer (0.5 seconds) to ensure the UI has processed the click
        # before the script moves to the next form field.
        time.sleep(0.5)

    def select_manager_of_vendor(self,value):
        drop_down = Select(self.driver.find_element(By.ID, self.dropdown_manager_of_vendor_id))
        drop_down.select_by_visible_text(value)

    #Code not written for 'Active' and 'Customer must change password' T11 [41mins]

    def enter_admin_comments(self,admincomments):
        self.driver.find_element(By.ID, self.text_enter_admin_comments_id).send_keys(admincomments)

    def click_save_button(self):
        self.driver.find_element(By.XPATH, self.button_save_xpath).click()

    #Code not written for 'Save and Continue Edit' button

    # list_item_customer_role_administrators_xpath = "//li[contains(text(),'Administrators')]"
    # list_item_customer_role_forum_moderators_xpath = "//li[contains(text(),'Forum Moderators')]"
    # list_item_customer_role_registered_xpath = "//li[contains(text(),'Registered')]"
    # list_item_customer_role_guests_xpath = "//li[contains(text(),'Guests')]"
    # list_item_customer_role_vendors_xpath = "//li[contains(text(),'Vendors')]"

    # elements = self.driver.find_elements(By.XPATH, self.list_newsletter_customer_role_xpath)
        #
        # customer_roles_field = elements[1]
        # customer_roles_field.click()
        # time.sleep(3)
        # #
        # if role == 'Registered':
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_registered_xpath)
        #
        #
        # elif role == 'Administrators':
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_administrators_xpath)
        #
        # elif role == 'Guests':
        #     # Here, User can be Registered or Guest [only one role at a time]
        #     time.sleep(3)
        #     self.driver.find_elements(By.XPATH,"//li[@class='select2-selection__choice']/span").click()
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_guests_xpath)
        #
        # elif role == 'Registered':
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_registered_xpath)
        #
        # elif role == 'Vendors':
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_vendors_xpath)
        #
        # else:
        #     self.listitem = self.driver.find_element(By.XPATH, self.list_item_customer_role_guests_xpath)
        #
        # time.sleep(3)
        # self.driver.execute_script("arguments[0].click();", self.listitem)

        # if role == 'Guests':
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_registered_xpath).click()
        #     time.sleep(2)
        #     customer_roles_field.click()
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_guests_xpath).click()
        #
        # elif role == 'Administrators':
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_administrators_xpath).click()
        #
        # elif role == 'Forum Moderators':
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_forum_moderators_xpath).click()
        #
        # elif role == 'Registered':
        #     pass
        #
        # elif role == 'Vendors':
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_vendors_xpath).click()
        #
        # else:
        #     self.driver.find_element(By.XPATH, self.list_item_customer_role_administrators_xpath).click()





        














