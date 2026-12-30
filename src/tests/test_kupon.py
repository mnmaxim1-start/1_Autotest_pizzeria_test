import allure
from src.actions.account_page import MyAccountPage
from src.actions.authoriz_section import AuthorizationSection
from src.actions.cart_page import CartPage
from src.actions.checkout_page import CheckoutPage
from src.actions.main_page import MainPage
from src.utils.constans import ONE_KUPON, FIRST_KUPON
from src.actions.kupon_section import KuponSection


@allure.story('2. Флоу с промокодом')
@allure.suite('Сценарий № 1')
class TestScript_1:
    @allure.title('Проверка отображения поля для ввода купона при оформлении заказа')
    def test_saleprod_1_1(self, selenium):
        with allure.step('Оформить заказ'):
            main_page = MainPage(selenium)
            cart_page = CartPage(selenium)
            checkout_page = CheckoutPage(selenium)
            kupon_section = KuponSection(selenium)
            my_account_page = MyAccountPage(selenium)
            authoriz_section = AuthorizationSection(selenium)
            with allure.step('Перейти по URL сайта'):
                main_page.go_to_url()
            with allure.step('Добавить в корзину Пиццу «Как у бабушки»'):
                main_page.hover_kak_babushki()
                main_page.click_cart_button()
                main_page.assert_choice_pizza()
            with allure.step('Авторизация пользователя'):
                my_account_page.button_my_account()
                authoriz_section.input_name_auth()
                authoriz_section.input_password_auth()
                authoriz_section.button_my_account()
                my_account_page.assert_menu_account()
            with allure.step('Перейти в оформление заказа'):
                cart_page.open_cart()
                cart_page.assert_name_cart()
                checkout_page.open_payment()
                checkout_page.assert_payment()
            with allure.step('Нажать на ссылку "Нажмите для ввода купона"'):
                kupon_section.button_ref()

    @allure.title(f'Проверка ввода валидного купона {ONE_KUPON}')
    def test_saleprod_2_1(self, selenium):
        kupon_section = KuponSection(selenium)
        with allure.step(f'Ввести в поле "Введите код купона" значение {ONE_KUPON} для применения скидки'):
            kupon_section.kupon_search()
        with allure.step('Нажать на кнопку "Применить купон"'):
            kupon_section.kupon_click()
            kupon_section.assert_good_kupon_click()

    @allure.title(f'Проверка применения валидного купона {ONE_KUPON} на итоговую сумму товаров')
    def test_saleprod_3_1(self, selenium):
        kupon_section = KuponSection(selenium)
        with allure.step('Выполнить скролл до раздела "Ваш заказ"'):
            kupon_section.assert_on_kupon_in_order()
            kupon_section.assert_price_kupon()


@allure.suite('Сценарий № 2')
class TestScript_2:
    @allure.title(f'Проверка ввода невалидного купона {FIRST_KUPON} для применения скидки')
    def test_nosaleprod_1_1(self, selenium):
        with allure.step('Оформить заказ'):
            main_page = MainPage(selenium)
            cart_page = CartPage(selenium)
            checkout_page = CheckoutPage(selenium)
            kupon_section = KuponSection(selenium)
            my_account_page = MyAccountPage(selenium)
            authoriz_section = AuthorizationSection(selenium)
            with allure.step('Перейти по URL сайта'):
                main_page.go_to_url()
            with allure.step('Добавить в корзину Пиццу «Как у бабушки»'):
                main_page.hover_kak_babushki()
                main_page.click_cart_button()
                main_page.assert_choice_pizza()
            with allure.step('Авторизация пользователя'):
                my_account_page.button_my_account()
                authoriz_section.input_name_auth()
                authoriz_section.input_password_auth()
                authoriz_section.button_my_account()
                my_account_page.assert_menu_account()
            with allure.step('Перейти в оформление заказа'):
                cart_page.open_cart()
                cart_page.assert_name_cart()
                checkout_page.open_payment()
                checkout_page.assert_payment()
            with allure.step('Нажать на ссылку "Нажмите для ввода купона"'):
                kupon_section.button_ref()
        with allure.step(f'Ввести в поле "Введите код купона" значение {FIRST_KUPON}'):
            kupon_section.kupon_search(kupon=FIRST_KUPON)
        with allure.step('Нажать на кнопку "Применить купон"'):
            kupon_section.kupon_click()
            kupon_section.assert_nevalid_kupon_click()

    @allure.title(f'Проверка применения невалидного купона {FIRST_KUPON} на итоговую сумму товаров')
    def test_nosaleprod_2_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Ваш заказ"'):
            kupon_section = KuponSection(selenium)
            kupon_section.assert_off_kupon_in_order()


@allure.suite('Сценарий № 3')
class TestScript_3:
    @allure.title(f'Проверка ввода купона {ONE_KUPON} для второго заказа товаров')
    def test_interceptionsaleprod_1_1(self, selenium):
        main_page = MainPage(selenium)
        cart_page = CartPage(selenium)
        checkout_page = CheckoutPage(selenium)
        kupon_section = KuponSection(selenium)
        my_account_page = MyAccountPage(selenium)
        authoriz_section = AuthorizationSection(selenium)
        with allure.step('Оформить заказ'):
            with allure.step('Перейти по URL сайта'):
                main_page.go_to_url()
            with allure.step('Добавить в корзину Пиццу «Как у бабушки»'):
                main_page.hover_kak_babushki()
                main_page.click_cart_button()
                main_page.assert_choice_pizza()
            with allure.step('Авторизация пользователя'):
                my_account_page.button_my_account()
                authoriz_section.input_name_auth()
                authoriz_section.input_password_auth()
                authoriz_section.button_my_account()
                my_account_page.assert_menu_account()
            with allure.step('Перейти в оформление заказа'):
                cart_page.open_cart()
                cart_page.assert_name_cart()
                checkout_page.open_payment()
                checkout_page.assert_payment()
            with allure.step('Нажать на ссылку "Нажмите для ввода купона"'):
                kupon_section.button_ref()
        with allure.step(f'Ввести в поле "Введите код купона" значение {ONE_KUPON}'):
            kupon_section.kupon_search()
        with allure.step('Нажать на кнопку "Применить купон"'):
            kupon_section.kupon_click()
            kupon_section.assert_good_kupon_click()

    @allure.title('Проверка устойчивости к серверной ошибке')
    def test_interceptionsaleprod_2_1(self, selenium):
        with allure.step('Приостановить отправку запроса на сервер при помощи инструмента разработчика'):
            kupon_section = KuponSection(selenium)
            kupon_section.requests_kupon()

    @allure.title(f'Проверка итоговой суммы товаров повторного ввода купона {ONE_KUPON}')
    def test_interceptionsaleprod_3_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Ваш заказ"'):
            kupon_section = KuponSection(selenium)
            kupon_section.assert_replay_developer_kupon_in_order()


@allure.suite('Сценарий № 4')
class TestScript_4:
    @allure.title(f'Проверка ввода повторного купона {ONE_KUPON} для применения скидки')
    def test_twosaleprod_1_1(self, selenium):
        main_page = MainPage(selenium)
        cart_page = CartPage(selenium)
        checkout_page = CheckoutPage(selenium)
        kupon_section = KuponSection(selenium)
        my_account_page = MyAccountPage(selenium)
        with allure.step('Оформление первого заказа'):
            with allure.step('Перейти по URL сайта'):
                main_page.go_to_url()
            with allure.step('Добавить в корзину Пиццу «Как у бабушки»'):
                main_page.hover_kak_babushki()
                main_page.click_cart_button()
                main_page.assert_choice_pizza()
            with allure.step('Регистрация пользователя'):
                my_account_page.button_my_account()
                my_account_page.button_registration()
                my_account_page.input_name_reg()
                my_account_page.input_mail_reg()
                my_account_page.input_password_reg()
                my_account_page.button_registration()
            with allure.step('Перейти в оформление заказа'):
                cart_page.open_cart()
                cart_page.assert_name_cart()
                checkout_page.open_payment()
                checkout_page.assert_payment()
            with allure.step('Нажать на ссылку "Нажмите для ввода купона"'):
                kupon_section.button_ref()
            with allure.step(f'Ввести в поле "Введите код купона" значение {ONE_KUPON}'):
                kupon_section.kupon_search()
            with allure.step('Нажать на кнопку "Применить купон"'):
                kupon_section.kupon_click()
                kupon_section.assert_good_kupon_click()
            with allure.step('Ввести данные пользователя для оформления заказа'):
                checkout_page = CheckoutPage(selenium)
                checkout_page.first_input()
                checkout_page.last_input()
                checkout_page.country_input()
                checkout_page.address_input()
                checkout_page.city_input()
                checkout_page.state_input()
                checkout_page.postcode_input()
                checkout_page.tel_input()
            with allure.step('Нажать на радиобаттон "Оплата при доставке"'):
                checkout_page.radiobutton()
            with allure.step('Нажать на чекбокс об ознакомлении соглашения о персональных данных'):
                checkout_page.checkbox()
            with allure.step('Нажать на кнопку "Оформить заказ"'):
                checkout_page.button_order()
        with allure.step('Оформление второго заказа'):
            with allure.step('Зайти на главную страницу сайта'):
                main_page.click_main_page()
            with allure.step('Добавить в корзину Пиццу «Как у бабушки»'):
                main_page.hover_kak_babushki()
                main_page.click_cart_button()
                main_page.assert_choice_pizza()
            with allure.step('Перейти в оформление заказа'):
                cart_page.open_cart()
                cart_page.assert_name_cart()
                checkout_page.open_payment()
                checkout_page.assert_payment()
            with allure.step('Нажать на ссылку "Нажмите для ввода купона"'):
                kupon_section.button_ref()
        with allure.step(f'Ввести в поле "Введите код купона" повторное значение {ONE_KUPON}'):
            kupon_section.kupon_search()
        with allure.step('Нажать на кнопку "Применить купон"'):
            kupon_section.kupon_click()
            kupon_section.assert_good_kupon_click()

    @allure.title(f'Проверка применения повторного купона {ONE_KUPON} на итоговую сумму товаров')
    def test_twosaleprod_2_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Ваш заказ"'):
            kupon_section = KuponSection(selenium)
            kupon_section.assert_replay_kupon_in_order()
