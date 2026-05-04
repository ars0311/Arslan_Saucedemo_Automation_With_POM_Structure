from selenium.webdriver.common.by import By

class InventoryPage:

    # Add Locators
    ADD_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_CARTT = (By.ID, "add-to-cart-sauce-labs-bike-light")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT = (By.ID, "checkout")

    # Fill Form
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    P_CODE = (By.ID, "postal-code")

    # Click on Continue and Finish
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver

    #Methods
    def add_cartone(self):
        self.driver.find_element(*self.ADD_CART).click()
        return self

    def add_carttwo(self):
        self.driver.find_element(*self.ADD_CARTT).click()
        return self

    def cart_icon(self):
        self.driver.find_element(*self.CART_ICON).click()
        return self

    def checkou(self):
        self.driver.find_element(*self.CHECKOUT).click()
        return self

    def enter_firstname(self, firstname):
        firstname_field = self.driver.find_element(*self.FIRST_NAME)
        firstname_field.clear()
        firstname_field.send_keys(firstname)
        return self

    def enter_secondname(self, secondname):
        secondname_field = self.driver.find_element(*self.LAST_NAME)
        secondname_field.clear()
        secondname_field.send_keys(secondname)
        return self

    def enter_zipcode(self, zipcode):
        zipcode_field = self.driver.find_element(*self.P_CODE)
        zipcode_field.clear()
        zipcode_field.send_keys(zipcode)
        return self

    def click_continue(self):
        self.driver.find_element(*self.CONTINUE).click()
        return self

    def click_finish(self):
        self.driver.find_element(*self.FINISH).click()
        return self