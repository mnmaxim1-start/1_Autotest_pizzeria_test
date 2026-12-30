from src.actions.base_page import BasePage
from selenium.webdriver.common.by import By
from src.utils.constans import FIRST_ORDER, PHONE_ORDER


class BonusPage(BasePage):

    name = (By.NAME, 'username')
    phone = (By.NAME, 'billing_phone')
    tab_bonus = (By.CSS_SELECTOR, '#menu-item-363 a')
    button_apply_card = (By.CSS_SELECTOR, '[name="bonus"]')
    good_text = (By.CSS_SELECTOR, "#bonus_main h3")

    def click_bonus_tab(self):
        _click_bonus = self.wait_visibility(self.tab_bonus)
        _click_bonus.click()

    def input_name(self):
        name_input = self.wait_visibility(self.name)
        name_input.send_keys(FIRST_ORDER)
        assert name_input.get_attribute('value') == FIRST_ORDER

    def input_phone(self):
        phone_input = self.wait_visibility(self.phone)
        phone_input.send_keys(PHONE_ORDER)
        assert phone_input.get_attribute('value') == PHONE_ORDER

    def assert_input_name(self):
        name_input = self.wait_visibility(self.name)
        assert name_input.get_attribute('value') == FIRST_ORDER

    def assert_input_phone(self):
        phone_input = self.wait_visibility(self.phone)
        assert phone_input.get_attribute('value') == PHONE_ORDER

    def click_apply_card(self):
        apply_card = self.wait_visibility(self.button_apply_card)
        apply_card.click()

    def modal_window(self):
        self.selenium.switch_to.alert.accept()

    def final_bonus(self):
        text_bonus = self.wait_visibility(self.good_text)
        assert 'Ваша карта оформлена!' == text_bonus.get_attribute('textContent')
        print('\n', "Пользователь успешно зарегистрировался в бонусной программе")
