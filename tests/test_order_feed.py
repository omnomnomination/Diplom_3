import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_appears_in_progress(self, driver, registered_user):
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        
        order_number = main_page.create_order(registered_user["email"], registered_user["password"])
        
        main_page.click_order_feed_tab()
        feed_page.wait_order_in_progress(order_number)
        
        in_progress_orders = feed_page.get_orders_in_progress()
        assert any(str(order_number) in num for num in in_progress_orders)

    @allure.title("Счётчик «Выполнено за всё время» увеличивается при создании заказа")
    def test_total_orders_increases(self, driver, registered_user):
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        
        main_page.click_order_feed_tab()
        total_before = feed_page.get_total_orders()
        
        main_page.click_constructor_tab()
        main_page.create_order(registered_user["email"], registered_user["password"])
        
        main_page.click_order_feed_tab()
        feed_page.wait_total_orders_increase(total_before)
        
        total_after = feed_page.get_total_orders()
        assert total_after > total_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается при создании заказа")
    def test_today_orders_increases(self, driver, registered_user):
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        
        main_page.click_order_feed_tab()
        today_before = feed_page.get_today_orders()
        
        main_page.click_constructor_tab()
        main_page.create_order(registered_user["email"], registered_user["password"])
        
        main_page.click_order_feed_tab()
        feed_page.wait_today_orders_increase(today_before)
        
        today_after = feed_page.get_today_orders()
        assert today_after > today_before