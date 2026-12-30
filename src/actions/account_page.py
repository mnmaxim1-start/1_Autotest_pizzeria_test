from faker import Faker
from src.actions.base_page import BasePage
from selenium.webdriver.common.by import By
from src.utils.constans import CHAPTER_ACCOUNT


class MyAccountPage(BasePage):
    fake: Faker
    button_myaccount = (By.XPATH, '//a[contains(., "Мой аккаунт")][1]')
    button_reg = (By.XPATH, '//button[contains(., "Зарегистрироваться")]')
    name = (By.CSS_SELECTOR, '[name="username"]')
    mail = (By.CSS_SELECTOR, '[name="email"]')
    password = (By.CSS_SELECTOR, '[name="password"]')
    name_account = (By.XPATH, '//p[contains(., "Привет")]')

    def __init__(self, selenium):
        super().__init__(selenium)
        self.fake = Faker()

    def generate_login(self):
        name_reg = self.fake.numerify('######')
        return 'SB' + name_reg

    def generate_email(self, domain='yandex.ru'):
        mail_reg = self.generate_login()
        return f'{mail_reg}@{domain}'

    def generate_password(self, min_length=8, max_length=11):
        while True:
            password_reg = self.fake.password()
            if min_length <= len(password_reg) <= max_length:
                return password_reg + '!'

    def button_my_account(self):
        button = self.wait_element_clickable(self.button_myaccount)
        button.click()

    def button_registration(self):
        button = self.wait_visibility(self.button_reg)
        button.click()

    def input_name_reg(self):
        exp_name = self.generate_login()
        input_name = self.wait_visibility(self.name)
        input_name.send_keys(exp_name)
        actual_value = input_name.get_attribute('value')
        self.wait_visibility(self.name)
        assert actual_value == exp_name

    def input_mail_reg(self):
        exp_email = self.generate_email()
        input_mail = self.wait_visibility(self.mail)
        input_mail.send_keys(exp_email)
        self.wait_visibility(self.mail)
        assert input_mail.get_attribute('value') == exp_email

    def input_password_reg(self):
        exp_password = self.generate_password()
        input_password = self.wait_visibility(self.password)
        input_password.send_keys(exp_password)
        self.wait_visibility(self.password)
        assert input_password.get_attribute('value') == exp_password

    def assert_menu_account(self):
        for exp_account in CHAPTER_ACCOUNT:
            locator_xpath = (By.XPATH, f'//a[contains(., "{exp_account}")]')
            info_data = self.wait_visibility(locator_xpath)
            assert exp_account.lower() in info_data.text.lower()
