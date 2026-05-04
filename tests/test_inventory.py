from pages.inventory_page import InventoryPage
import time


class TestInventory:

    def test_inventory(self, login):
        inventory = InventoryPage(login)
        time.sleep(2)

        inventory.add_cartone()
        print("One Item Added")
        time.sleep(1)

        inventory.add_carttwo()
        print("Two Item Added")
        time.sleep(1)

        inventory.cart_icon()
        print("Cart Click")
        time.sleep(1)

        inventory.checkou()
        print("Checkout Click")
        time.sleep(1)

        inventory.enter_firstname("ARSLAN")
        inventory.enter_secondname("SAJID")
        inventory.enter_zipcode("54500")
        print("Enter Form Details")
        time.sleep(1)

        inventory.click_continue()
        print("Continue Click")
        time.sleep(1)

        inventory.click_finish()
        print("Finish Successfully")
        time.sleep(2)

        #Verify Purchase
        assert "checkout-complete" in login.current_url, "Purchase failed!"
        print("Test Passed!")