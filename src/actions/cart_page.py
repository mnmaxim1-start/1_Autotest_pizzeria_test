from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from src.actions.base_page import BasePage


class CartPage(BasePage):
    tab_cart = (By.CSS_SELECTOR, '#menu-item-29')
    name_cart = (By.XPATH, '//span[contains(text(), "Корзина")]')
    place_number = (By.XPATH, "(//input[@type='number'])[1]")
    button = (By.XPATH, '//button[contains(., "Обновить корзину")]')
    button_delete = (By.CSS_SELECTOR, '[data-product_id="425"]')
    tab_checkout = (By.XPATH, '//*[contains(text(), "ПЕРЕЙТИ К ОПЛАТЕ")]')
    menu = (By.XPATH, '//a[contains(., "Меню")]')

    def open_cart(self):
        click_cart = self.wait_visibility(self.tab_cart)
        click_cart.click()

    def assert_name_cart(self):
        cart_chapter = self.wait_visibility(self.name_cart)
        assert 'Корзина' in cart_chapter.get_attribute('textContent')

    def click_place(self):
        click_place = self.wait_visibility(self.place_number)
        click_place.click()

    def input_number(self):
        element = self.wait_visibility(self.place_number)
        hover_input = self.hover(element)
        hover_input.send_keys(Keys.BACKSPACE + '2').perform()

    def click_in_button(self):
        _click_in_button = self.wait_visibility(self.button)
        _click_in_button.click()

    def delete_position(self):
        position = self.wait_visibility(self.button_delete)
        position.click()
