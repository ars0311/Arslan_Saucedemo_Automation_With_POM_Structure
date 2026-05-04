import time
from pages.logout_page import LogoutPage


class TestLogout:

    def test_logout(self, login):
        Logout = LogoutPage(login)
        time.sleep(2)

        Logout.click_menu()
        print("Click on Menu Bar")
        time.sleep(2)
        Logout.click_logout()
        print("Click on Logout")
        time.sleep(2)

        # Verify Logout
        assert "saucedemo.com" in login.current_url, "Logout failed!"
        print("Test Passed! Logout Successful")