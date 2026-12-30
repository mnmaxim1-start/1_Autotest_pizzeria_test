from selenium.webdriver.common.by import By
from src.actions.base_page import BasePage
from src.utils.constans import SIDES_PIZZA


class PizzaPage(BasePage):
    board = (By.CSS_SELECTOR, '#board_pack')
    sides_pizza = (By.XPATH, '//*[contains(text(), "Колбасный")]')
    cart = (By.CSS_SELECTOR, '[name="add-to-cart"]')
    text_add_cart = (By.XPATH, "//div[@class='woocommerce-message'][contains(., 'Вы отложили “Пицца «4 в 1»”')]")

    def select_board(self):
        click_board = self.wait_visibility(self.board)
        click_board.click()

    def assert_name_board(self):
        for expected_sides in SIDES_PIZZA:
            locator_sides = (By.XPATH, f'//*[contains(text(), "{expected_sides}")]')
            sides = self.wait_visibility(locator_sides)
            assert sides.text == expected_sides

    def choice_board(self):
        select = self.wait_visibility(self.sides_pizza)
        select.click()
        assert select.is_displayed() is True

    def button_cart(self):
        button = self.wait_visibility(self.cart)
        button.click()

    def assert_add_to_cart(self):
        more = self.wait_visibility(self.text_add_cart)
        assert 'Вы отложили' in more.get_attribute('textContent')
