from selenium.webdriver.common.by import By


class LoginPage:

    #Add Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    FLASH_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.driver.get("http://www.saucedemo.com/")

    def enter_username(self, username):
        username_field = self.driver.find_element(*self.USERNAME_INPUT)
        username_field.clear()
        username_field.send_keys(username)
        return self

    def enter_password(self, password):
        password_field = self.driver.find_element(*self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
        return self

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        return self

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_flash_message(self):
        """Get error or success message"""
        try:
            message_element = self.driver.find_element(*self.FLASH_MESSAGE)
            return message_element.text.strip()
        except:
            return "No message"

    def get_current_url(self):
        return self.driver.current_url