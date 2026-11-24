from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from seletools.actions import drag_and_drop
from locators.main_page_locators import MainPageLocators
import time

class MainPage(BasePage):
    def click_constructor_tab(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_TAB)

    def click_order_feed_tab(self):
        self.click_element(MainPageLocators.ORDER_FEED_TAB)

    def click_ingredient(self):
        self.click_element(MainPageLocators.INGREDIENT_BUN)

    def close_modal(self):
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    def is_modal_displayed(self):
        return self.find_element(MainPageLocators.MODAL_WINDOW).is_displayed()

    def wait_modal_closed(self):
        return self.wait_for_element_invisible(MainPageLocators.MODAL_WINDOW)

    def get_ingredient_count(self):
        return int(self.get_text(MainPageLocators.INGREDIENT_COUNTER))

    def is_on_constructor_page(self):
        url = self.get_current_url()
        return url.endswith('/') or url == "https://stellarburgers.education-services.ru"

    def is_on_order_feed_page(self):
        return "/feed" in self.get_current_url()

    def login(self, email, password):
        self.click_element(MainPageLocators.LOGIN_BUTTON_HEADER)
        self.wait_for_element_visible(MainPageLocators.EMAIL_INPUT)
        self.find_element(MainPageLocators.EMAIL_INPUT).send_keys(email)
        self.find_element(MainPageLocators.PASSWORD_INPUT).send_keys(password)
        self.click_element(MainPageLocators.SUBMIT_LOGIN_BUTTON)
        self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_TAB)

    def drag_ingredient_to_cart(self):
        bun_img = self.find_element(MainPageLocators.INGREDIENT_BUN_IMG)
        target = self.find_element(MainPageLocators.DROP_ZONE)
        drag_and_drop(self.driver, bun_img, target)
        self.wait_for_element_visible(MainPageLocators.BUN_IN_CART)

    def create_order(self, email, password):
        self.login(email, password)
        
        bun = self.find_element(MainPageLocators.INGREDIENT_BUN_IMG) 
        target = self.find_element(MainPageLocators.DROP_ZONE)
        
        drag_and_drop(self.driver, bun, target)
        self.wait_for_condition(EC.element_to_be_clickable(MainPageLocators.CHECKOUT_BUTTON))
        
        self.click_element(MainPageLocators.CHECKOUT_BUTTON)
        
        # Ждем, пока номер не станет не 9999
        for _ in range(10):
            order_number = self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)
            if order_number != "9999":
                break
            time.sleep(1)
            
        self.close_modal()
        return order_number