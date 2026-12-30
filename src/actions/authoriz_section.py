from selenium.webdriver.common.by import By
from src.actions.base_page import BasePage
from src.utils.constans import LOGIN_AUTH, PASSWORD_AUTH


class AuthorizationSection(BasePage):
    name_auth = (By.CSS_SELECTOR, '[name="username"]')
    password_auth = (By.CSS_SELECTOR, '[name="password"]')
    button_auth = (By.XPATH, '//button[@value="Войти"]')

    def input_name_auth(self):
        name = self.wait_visibility(self.name_auth)
        name.send_keys(LOGIN_AUTH)

    def input_password_auth(self):
        password = self.wait_visibility(self.password_auth)
        password.send_keys(PASSWORD_AUTH)

    def button_my_account(self):
        button = self.wait_visibility(self.button_auth)
        button.click()
