from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_TAB = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_TAB = (By.XPATH, "//a[@href='/feed']")
    INGREDIENT_BUN = (By.XPATH, "//p[text()='Краторная булка N-200i']")
    
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]")
    CLOSE_MODAL_BUTTON = (By.CSS_SELECTOR, "button.Modal_modal__close__TnseK")
    INGREDIENT_COUNTER = (By.XPATH, "//a[.//p[text()='Краторная булка N-200i']]//p[contains(@class, 'counter_counter__num')]")

    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow')]")
    DROP_ZONE = (By.XPATH, "//img[@alt='Перетяните булочку сюда (низ)']")
    BUN_IN_CART = (By.XPATH, "//span[contains(@class, 'constructor-element__text') and contains(text(), 'Краторная булка N-200i')]")
    INGREDIENT_BUN_IMG = (By.XPATH, "//img[@alt='Краторная булка N-200i']")

    LOGIN_BUTTON_HEADER = (By.XPATH, "//button[text()='Войти в аккаунт']")
    EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    SUBMIT_LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")