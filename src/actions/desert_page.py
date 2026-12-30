from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from src.actions.base_page import BasePage


class DesertPage(BasePage):
    menu = (By.CSS_SELECTOR, '#menu-item-389')
    desert = (By.CSS_SELECTOR, '#menu-item-391')
    price = (By.XPATH, '(//span[contains(@class, "ui-slider-handle")])[2]')
    button_apply = (By.XPATH, '//button[contains(., "Применить")]')
    button_cart = (By.CSS_SELECTOR, '[data-product_id="433"]')
    button_details = (By.XPATH, '//a[contains(., "Подробнее")]')
    text_delete = (By. XPATH, '//div[(@class= "woocommerce-message") and contains(., "удален. Вернуть?")]')

    def wait_for_dom_stable(self):
        WebDriverWait(self.selenium, 10)

    def hover_menu(self):
        menu = self.wait_visibility(self.menu)
        self.hover_perform(menu)

    def hover_desert(self):
        desert = self.wait_visibility(self.desert)
        self.hover_perform(desert)

    def click_desert(self):
        cursor_desert = self.wait_visibility(self.desert)
        cursor_desert.click()

    def price_desert(self):
        cursor_price = self.wait_visibility(self.price)
        for _ in range(5):
            cursor_price.send_keys(Keys.CONTROL + Keys.ARROW_LEFT)

    def button_apply_desert(self):
        click_desert = self.wait_visibility(self.button_apply)
        click_desert.click()
        return click_desert

    def button_cart_desert(self):
        click_button = self.wait_visibility(self.button_cart)
        click_button.click()
        return click_button

    def assert_cart_desert(self):
        more = self.wait_visibility(self.button_details)
        assert 'Подробнее' in more.get_attribute('textContent')
