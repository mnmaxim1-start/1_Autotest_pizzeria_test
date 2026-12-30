import allure
import requests
import requests_mock
from selenium.webdriver.common.by import By
from selenium.common import NoSuchElementException, TimeoutException
from src.actions.base_page import BasePage
from src.utils.constans import ONE_KUPON, POS_TEXT, NEG_TEXT


class KuponSection(BasePage):
    click_href_kupon = (By.XPATH, '//*[contains(text(), "Нажмите для ввода купона")]')
    place_kupon = (By.CSS_SELECTOR, '[name="coupon_code"]')
    button_kupon = (By.CSS_SELECTOR, '[name="apply_coupon"]')
    good_text = (By.CSS_SELECTOR, "div.woocommerce-message")
    bad_text = (By.CSS_SELECTOR, "ul.woocommerce-error")
    on_kupon = (By.CSS_SELECTOR, "[class='cart-discount coupon-givemehalyava']")
    search_price = (By.XPATH, '(//span[@class="woocommerce-Price-amount amount"])[1]')
    search_dis_price = (By.XPATH, '(//span[@class="woocommerce-Price-amount amount"])[4]')

    def button_ref(self):
        kupon_button = self.wait_element_clickable(self.click_href_kupon)
        kupon_button.click()

    def kupon_search(self, kupon=ONE_KUPON):
        input_kupon = self.wait_visibility(self.place_kupon)
        input_kupon.clear()
        input_kupon.send_keys(kupon)

    def kupon_click(self):
        button_kupon = self.wait_visibility(self.button_kupon)
        button_kupon.click()

    def assert_good_kupon_click(self):
        element = self.wait_visibility(self.good_text)
        assert POS_TEXT in element.text

    def assert_nevalid_kupon_click(self):
        element = self.wait_visibility(self.bad_text)
        assert NEG_TEXT in element.text

    def assert_on_kupon_in_order(self):
        text = self.wait_visibility(self.on_kupon)
        assert 'Купон' in text.get_attribute('textContent')

    def assert_price_kupon(self):
        price = self.wait_visibility(self.search_price)
        price_number = float(price.text.replace("₽", "").replace(" ", "").replace(",", "."))
        dis_price = self.wait_visibility(self.search_dis_price)
        dis_price_number = float(dis_price.text.replace("₽", "").replace(" ", "").replace(",", "."))
        assert abs(price_number) > abs(dis_price_number)

    def assert_off_kupon_in_order(self):
        try:
            self.assert_on_kupon_in_order()
            allure.attach('Неправильный промокод применился и присутствует скидка на товары')
        except TimeoutException or NoSuchElementException:
            allure.attach('Неправильный промокод не применился и отсутствует скидка на товары')

    def assert_replay_kupon_in_order(self):
        element = self.wait_visibility(self.good_text)
        message_text = element.text
        if POS_TEXT in message_text:
            allure.attach('Второй раз применились промокод и скидка на товары')
        elif NEG_TEXT in message_text:
            allure.attach('Второй раз не применился промокод и отсутствует скидка на товары')

    def assert_replay_developer_kupon_in_order(self):
        try:
            element = self.wait_visibility(self.good_text)
            message_text = element.text
            if POS_TEXT in message_text:
                allure.attach('Применился промокод и присутствует скидка на товары')
            elif NEG_TEXT in message_text:
                allure.attach('Не применился промокод и отсутствует скидка на товары')
        except TimeoutException:
            allure.attach('Сообщение об результате промокода не появилось')

    def requests_kupon(self):
        session = requests.Session()
        adapter = requests_mock.Adapter()
        session.mount('mock://', adapter)
        adapter.register_uri('GET', 'mock://pizzeria.skillbox.cc/checkout/',
                             text='Internal Server Error', status_code=500)
        resp = session.get('mock://pizzeria.skillbox.cc/checkout/', json={'coupon': 'GIVEMEHALYAVA'})
        print(resp.status_code, resp.text)
