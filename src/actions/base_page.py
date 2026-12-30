from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, selenium):
        self.selenium = selenium
        self.wait = WebDriverWait(selenium, 5)
        self.selenium.maximize_window()
        self.selenium.implicitly_wait(5)

    def wait_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def hover(self, locator):
        actions = ActionChains(self.selenium)
        return actions.move_to_element(locator)

    def hover_perform(self, locator):
        actions = ActionChains(self.selenium)
        return actions.move_to_element(locator).perform()
