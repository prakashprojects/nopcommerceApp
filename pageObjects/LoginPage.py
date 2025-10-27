import time
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
     textbox_username_id = "Email"
     textbox_password_id = "Password"
     button_login_xpath = "//button[@type='submit']"
     link_logout_linktext = "Logout"
     # link_logout_css = "a[href*='logout']"

     def __init__(self,driver):
         self.driver = driver
         self.wait = WebDriverWait(driver, 20)  # global explicit wait


     # def enter_username(self, username):
     #         # Wait until the element is visible
     #     self.wait.until(EC.visibility_of_element_located((By.ID, self.textbox_username_id)))
     #     self.driver.find_element(By.ID, self.textbox_username_id).clear()
     #     self.driver.find_element(By.ID, self.textbox_username_id).send_keys(username)

     def enter_username(self, username):
         # Wait until the element is visible
         self.wait.until(EC.visibility_of_element_located((By.ID, self.textbox_username_id)))

         # 1. Clear any existing value.
         self.driver.find_element(By.ID, self.textbox_username_id).clear()

         # 2. CRITICAL FIX: Select all and delete to defeat autofill.
         #    This is the key to ensuring the field is truly empty.
         self.driver.find_element(By.ID, self.textbox_username_id).send_keys(Keys.CONTROL + 'a')
         self.driver.find_element(By.ID, self.textbox_username_id).send_keys(Keys.DELETE)

         # 3. Enter the new username.
         self.driver.find_element(By.ID, self.textbox_username_id).send_keys(username)


     def enter_password(self,password):
         self.wait.until(EC.visibility_of_element_located((By.ID, self.textbox_password_id)))
         self.driver.find_element(By.ID,self.textbox_password_id).clear()
         self.driver.find_element(By.ID,self.textbox_password_id).send_keys(password)

         # ----------------------------------------------------------------------
         # >>> NEW METHOD FOR VISUAL CLEANUP <<<
         # ----------------------------------------------------------------------
     def clear_login_fields(self):
         # 1. Clear Username Field (Guaranteed to defeat visual autofill)
         self.driver.find_element(By.ID, self.textbox_username_id).send_keys(Keys.CONTROL + 'a')
         self.driver.find_element(By.ID, self.textbox_username_id).send_keys(Keys.DELETE)
         # Clear ensures no partial text remains
         self.driver.find_element(By.ID, self.textbox_username_id).clear()

         # 2. Clear Password Field (Guaranteed to defeat visual autofill)
         self.driver.find_element(By.ID, self.textbox_password_id).send_keys(Keys.CONTROL + 'a')
         self.driver.find_element(By.ID, self.textbox_password_id).send_keys(Keys.DELETE)
         # Clear ensures no partial text remains
         self.driver.find_element(By.ID, self.textbox_password_id).clear()



     def click_loginbutton(self):
         self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_login_xpath)))
         self.driver.find_element(By.XPATH,self.button_login_xpath).click()


     def click_logout(self):
         self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, self.link_logout_linktext)))
         self.driver.find_element(By.LINK_TEXT,self.link_logout_linktext).click()