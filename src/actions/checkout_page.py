from selenium.webdriver.common.by import By
from src.actions.base_page import BasePage
from src.utils.constans import FIRST_ORDER, LAST_ORDER, STREET_ORDER, CITY_ORDER, STATE_ORDER, POSTCODE_ORDER, \
    PHONE_ORDER, INFO_ORDER, NAME_DETAIL_ORDER, INFO_ADDRESS


class CheckoutPage(BasePage):
    tab_checkout = (By.XPATH, '//*[contains(text(), "ПЕРЕЙТИ К ОПЛАТЕ")]')
    text_checkout = (By.XPATH, '//span[contains(text(), "Оформление заказа")]')
    text_input_kupon = (By.XPATH, '//*[contains(text(), "Нажмите для ввода купона")]')
    text_input_auth = (By.XPATH, '//*[contains(text(), "Авторизуйтесь")]')
    first_name = (By.CSS_SELECTOR, '[name="billing_first_name"]')
    last_name = (By.CSS_SELECTOR, '[name="billing_last_name"]')
    select_country = (By.XPATH, '//span[@class="select2-selection__arrow"]')
    enter_location = (By.XPATH, "//li[contains(@class, 'select2-results') and contains(text(), 'Russia')]")
    region_russia = (By.XPATH, '//span[@class="select2-selection__rendered"]')
    address_street = (By.CSS_SELECTOR, '[name="billing_address_1"]')
    city = (By.CSS_SELECTOR, '[name="billing_city"]')
    state = (By.CSS_SELECTOR, '[name="billing_state"]')
    postcode = (By.CSS_SELECTOR, '[name="billing_postcode"]')
    mobile = (By.CSS_SELECTOR, '[name="billing_phone"]')
    date = (By.CSS_SELECTOR, '[name="order_date"]')
    radiobutton_click = (By.CSS_SELECTOR, '#payment_method_cod')
    checkbox_click = (By.CSS_SELECTOR, '#terms')
    button_order_click = (By.XPATH, '//button[contains(., "Оформить заказ")]')
    sum_order = (By.XPATH, '(//*[contains(text(), "1095")])[2]')
    info_order = (By.XPATH, '(//*[contains(text(), "Оплата при доставке")])[2]')

    def open_payment(self):
        but_pay = self.wait_visibility(self.tab_checkout)
        but_pay.click()

    def assert_payment(self):
        proceed = self.wait_visibility(self.text_checkout)
        assert 'Оформление заказа' in proceed.get_attribute('textContent')

    def assert_kupon_auth(self):
        kupon = self.wait_visibility(self.text_input_kupon)
        author = self.wait_visibility(self.text_input_auth)
        assert "Нажмите для ввода купона" in kupon.get_attribute('textContent')
        assert "Авторизуйтесь" in author.get_attribute('textContent')

    def first_input(self):
        first = self.wait_visibility(self.first_name)
        first.clear()
        first.send_keys(FIRST_ORDER)
        assert first.get_attribute('value') == FIRST_ORDER

    def last_input(self):
        last = self.wait_visibility(self.last_name)
        last.clear()
        last.send_keys(LAST_ORDER)
        assert last.get_attribute('value') == LAST_ORDER

    def country_input(self):
        select = self.wait_visibility(self.select_country)
        select.click()
        sel_region = self.wait_visibility(self.enter_location)
        sel_region.click()
        region = self.wait_visibility(self.region_russia)
        assert region.get_attribute('textContent') == 'Russia'

    def address_input(self):
        address = self.wait_visibility(self.address_street)
        address.clear()
        address.send_keys(STREET_ORDER)
        assert address.get_attribute('value') == STREET_ORDER

    def city_input(self):
        city = self.wait_visibility(self.city)
        city.clear()
        city.send_keys(CITY_ORDER)
        assert city.get_attribute('value') == CITY_ORDER

    def state_input(self):
        state = self.wait_visibility(self.state)
        state.clear()
        state.send_keys(STATE_ORDER)
        assert state.get_attribute('value') == STATE_ORDER

    def postcode_input(self):
        postcode = self.wait_visibility(self.postcode)
        postcode.clear()
        postcode.send_keys(POSTCODE_ORDER)
        assert postcode.get_attribute('value') == POSTCODE_ORDER

    def tel_input(self):
        tel = self.wait_visibility(self.mobile)
        tel.clear()
        tel.send_keys(PHONE_ORDER)
        assert tel.get_attribute('value') == PHONE_ORDER

    def date_input(self):
        date = self.wait_visibility(self.date)
        date.send_keys('12122025')

    def radiobutton(self):
        order_press = self.wait_visibility(self.radiobutton_click)
        order_press.click()
        assert order_press.is_selected() is True

    def checkbox(self):
        terms_press = self.wait_visibility(self.checkbox_click)
        terms_press.click()
        assert terms_press.is_selected() is True

    def button_order(self):
        name_button = self.wait_visibility(self.button_order_click)
        name_button.click()

    def assert_order(self):
        for exp_txt in INFO_ORDER:
            locator = (By.XPATH, f'//li[contains(text(), "{exp_txt}")]')
            order = self.wait_visibility(locator)
            assert exp_txt.lower() in order.text.lower()

    def asser_detail_order(self):
        for exp_name in NAME_DETAIL_ORDER:
            locator = (By.XPATH, f'//*[contains(text(), "{exp_name}")]')
            detail_order = self.wait_visibility(locator)
            assert exp_name.lower() in detail_order.text.lower()
        money = self.wait_visibility(self.sum_order)
        delivery = self.wait_visibility(self.info_order)
        assert '1095' in money.get_attribute('textContent')
        assert 'Оплата при доставке' == delivery.get_attribute('textContent')

    def assert_address(self):
        for exp_info in INFO_ADDRESS:
            locator = (By.XPATH, f'//address[contains(., "{exp_info}")]')
            search_info = self.wait_visibility(locator)
            assert exp_info.lower() in search_info.text.lower()
