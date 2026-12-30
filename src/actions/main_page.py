from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from src.actions.base_page import BasePage


class MainPage(BasePage):
    BASE_URL = 'https://pizzeria.skillbox.cc/'
    pizza_4_in_1 = (By.XPATH, '(//*[contains(text(), "Пицца «4 в 1»")])[1]')
    pizza_kak_babushki = (By.XPATH, '(//*[contains(text(), "Пицца «Как у бабушки»")])[2]')
    new_img_slider = (By.XPATH, '(//*[contains(text(), "Пицца «Пепперони»")])[2]')
    cart = (By.XPATH, '(//*[@data-product_id="423"])[2]')
    button_details = (By.XPATH, '//a[contains(., "Подробнее")]')
    text_add_cart = (By.XPATH, '//a[contains(@ title, "View your shopping cart")]')
    button_next = (By.CSS_SELECTOR, 'a.slick-next')
    button_prev = (By.CSS_SELECTOR, 'a.slick-prev')
    tab_main = (By.CSS_SELECTOR, '#menu-item-26')

    def go_to_url(self):
        self.selenium.get(self.BASE_URL)

    def get_title(self):
        assert 'Pizzeria — Пиццерия' in self.selenium.title

    def click_main_page(self):
        click_main = self.wait_visibility(self.tab_main)
        click_main.click()

    def hover_pizza_4_in_1(self):
        element_1 = self.wait_element_clickable(self.pizza_4_in_1)
        self.hover_perform(element_1)

    def wait_img_right(self):
        element = self.wait_visibility(self.new_img_slider)
        assert 'Пепперони' in element.get_attribute('textContent')

    def click_right_slider(self):
        button_right = self.wait_visibility(self.button_next)
        button_right.click()

    def click_left_slider(self):
        actions = ActionChains(self.selenium)
        element_1 = self.wait_visibility(self.button_prev)
        button_left = actions.move_to_element(element_1)
        button_left.pause(0.5).click().perform()

    def wait_img_left(self):
        element = self.wait_visibility(self.pizza_4_in_1)
        assert '4 в 1' in element.get_attribute('textContent')

    def click_pizza_4_in_1_img(self):
        card_product = self.wait_visibility(self.pizza_4_in_1)
        card_product.click()

    def hover_kak_babushki(self):
        element_1 = self.wait_visibility(self.pizza_kak_babushki)
        self.hover_perform(element_1)

    def click_cart_button(self):
        card_product = self.wait.until(EC.presence_of_element_located(self.cart))
        card_product.click()

    def assert_choice_pizza(self):
        more = self.wait_visibility(self.button_details)
        assert 'Подробнее' in more.get_attribute('textContent')
        actual_bag = self.wait_visibility(self.text_add_cart)
        assert '480' in actual_bag.get_attribute('textContent')
