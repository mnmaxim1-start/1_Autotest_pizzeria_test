import allure
from src.actions.bonus_page import BonusPage
from src.actions.main_page import MainPage
from src.utils.constans import FIRST_ORDER, PHONE_ORDER


@allure.story('3.Флоу с бонусной системой')
class TestBonus:
    @allure.title('Открытие вкладки "Бонусная программа"')
    def test_funcbonus_1_1(self, selenium):
        bonus_page = BonusPage(selenium)
        main_page = MainPage(selenium)
        with allure.step('Перейти по URL сайта'):
            main_page.go_to_url()
        with allure.step('Зайти во вкладку "Бонусная программа"'):
            bonus_page.click_bonus_tab()

    @allure.title('Проверка заполнения валидных имени и фамилии в бонусной программе')
    def test_funcbonus_2_1(self, selenium):
        bonus_page = BonusPage(selenium)
        with allure.step(f'Ввести в поле "Имя" значение {FIRST_ORDER}'):
            bonus_page.input_name()
        with allure.step(f'Ввести в поле "Телефон" значение {PHONE_ORDER}'):
            bonus_page.input_phone()
        with allure.step('Убедиться в валидности введенных значений в полях "Имя" и "Телефон"'):
            bonus_page.assert_input_name()
            bonus_page.assert_input_phone()

    @allure.title('Проверка работы кнопки "Оформить карту" в бонусной программе')
    def test_funcbonus_3_1(self, selenium):
        bonus_page = BonusPage(selenium)
        with allure.step('Нажать на кнопку "Оформить карту"'):
            bonus_page.click_apply_card()
            bonus_page.modal_window()

    @allure.title('Проверка работы кнопки "Оформить карту" в бонусной программе')
    def test_funcbonus_4_1(self, selenium):
        bonus_page = BonusPage(selenium)
        with allure.step('Убедиться, в том что пользователь зарегистрирован в бонусной программе'):
            bonus_page.final_bonus()
