from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators

class OrderFeedPage(BasePage):
    def get_total_orders(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS))

    def get_today_orders(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_ORDERS))

    def get_orders_in_progress(self):
        elements = self.find_elements(OrderFeedPageLocators.IN_PROGRESS_ORDERS)
        return [el.text for el in elements]

    def wait_total_orders_increase(self, old_value):
        self.wait_for_condition(lambda _: self.get_total_orders() > old_value)

    def wait_today_orders_increase(self, old_value):
        self.wait_for_condition(lambda _: self.get_today_orders() > old_value)
        
    def wait_order_in_progress(self, order_number):
        self.wait_for_condition(
          lambda _: any(str(order_number) in num for num in self.get_orders_in_progress())
       )
