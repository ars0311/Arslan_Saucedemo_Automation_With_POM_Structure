from selenium.webdriver.common.by import By

class LogoutPage:

    # Add Locators
    Menu_Bar = (By.ID, "react-burger-menu-btn")
    Logout = (By.ID, "logout_sidebar_link")

    #Methods
    def __init__(self, driver):
        self.driver = driver

    #Methods
    def click_menu(self):
        self.driver.find_element(*self.Menu_Bar).click()
        return self

    def click_logout(self):
        self.driver.find_element(*self.Logout).click()
        return self