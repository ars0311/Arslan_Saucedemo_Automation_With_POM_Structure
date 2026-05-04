import pytest
from pages.login_page import LoginPage


class TestLogin:

    def test_valid_login(self, driver):

        login_page = LoginPage(driver)

        #Add Valid Credentials
        login_page.login("standard_user", "secret_sauce")

        #Get Current Url After Login
        current_url = login_page.get_current_url()
        assert "inventory" in current_url, f"Login failed, still at: {current_url}"

        print("Valid login test passed!")

    def test_invalid_username(self, driver):

        #Add InValid Credentials
        login_page = LoginPage(driver)

        login_page.login("Arslan", "secret_sauce")

        error_msg = login_page.get_flash_message()
        assert "Username and password do not match" in error_msg

        print("Invalid username test passed!")

    def test_invalid_password(self, driver):
        login_page = LoginPage(driver)

        login_page.login("standard_user", "wrong_password")

        error_msg = login_page.get_flash_message()
        assert "Username and password do not match" in error_msg

        print("Invalid password test passed!")

    def test_empty_credentials(self, driver):
        """Empty username/password test"""
        login_page = LoginPage(driver)

        login_page.login("", "")

        error_msg = login_page.get_flash_message()
        assert "Username is required" in error_msg

        print("Empty credentials test passed!")