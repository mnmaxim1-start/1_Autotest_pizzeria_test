import allure
from src.actions.account_page import MyAccountPage
from src.actions.cart_page import CartPage
from src.actions.checkout_page import CheckoutPage
from src.actions.desert_page import DesertPage
from src.actions.main_page import MainPage
from src.actions.pizza_page import PizzaPage
from src.utils.constans import STREET_ORDER, CITY_ORDER, \
    STATE_ORDER, POSTCODE_ORDER, PHONE_ORDER, FIRST_ORDER, LAST_ORDER


@allure.feature('Итоговая работа по курсу "Автотест Python. Базовая часть')
@allure.story('Проект по автоматизации тестирования сайта Pizzeria на Python')
class TestExample:
    @allure.title('Открытие главной страницы пиццерии https://pizzeria.skillbox.cc')
    def test_homepage_1_1(self, selenium):
        with allure.step('Перейти по URL сайта'):
            main_page = MainPage(selenium)
            main_page.go_to_url()
            main_page.get_title()

    @allure.title('Проверка на появление слайдеров при наведении курсора')
    def test_slider_pizza_1_1(self, selenium):
        with allure.step('Навести курсор на изображение с пиццами'):
            main_page = MainPage(selenium)
            main_page.hover_pizza_4_in_1()
            main_page.wait_img_left()

    @allure.title('Проверка работы кнопки "вправо" слайдера')
    def test_slider_pizza_2_1(self, selenium):
        with allure.step('Нажать на кнопку "вправо" слайдера'):
            main_page = MainPage(selenium)
            main_page.click_right_slider()
            main_page.wait_img_right()

    @allure.title('Проверка работы кнопки "влево" слайдера')
    def test_slider_pizza_3_1(self, selenium):
        with allure.step('Нажать на кнопку "влево" слайдера'):
            main_page = MainPage(selenium)
            main_page.click_left_slider()
            main_page.wait_img_left()

    @allure.title('Проверка на появление кнопки "В корзину" при наведении курсора')
    def test_button_pizza_1_1(self, selenium):
        with allure.step('Навести курсор на изображение пиццы "Как у бабушки"'):
            main_page = MainPage(selenium)
            main_page.hover_kak_babushki()

    @allure.title('Проверка работы кнопки "В корзину" для пиццы "Как у бабушки" находящихся на главной странице')
    def test_button_pizza_2_1(self, selenium):
        with allure.step('Нажать на кнопку "В корзину"'):
            main_page = MainPage(selenium)
            main_page.click_cart_button()
            main_page.assert_choice_pizza()

    @allure.title('Проверка отображения карточки пиццы "4 в 1"')
    def test_viewpizza_1_1(self, selenium):
        main_page = MainPage(selenium)
        with allure.step('Навести курсор на изображение пиццы "4 в 1"'):
            main_page.hover_pizza_4_in_1()
        with allure.step('Нажать курсором на изображение пиццы "4 в 1"'):
            main_page.click_pizza_4_in_1_img()

    @allure.title('Отображение селекта по выбору борта для пиццы')
    def test_viewpizza_2_1(self, selenium):
        pizza_page = PizzaPage(selenium)
        with allure.step('Нажать на поле "Выбор борта для пиццы"'):
            pizza_page.select_board()
            pizza_page.assert_name_board()

    @allure.title('Проверка работы по выбору борта "Колбасный "для пиццы "4 в 1"')
    def test_viewpizza_3_1(self, selenium):
        pizza_page = PizzaPage(selenium)
        with allure.step('Выбрать "колбасный" борт'):
            pizza_page.choice_board()

    @allure.title('Функциональность кнопки "В корзину" для пиццы "4 в 1" в разделе "Меню"')
    def test_viewpizza_4_1(self, selenium):
        pizza_page = PizzaPage(selenium)
        with allure.step('Нажать на кнопку "В корзину"'):
            pizza_page.button_cart()
            pizza_page.assert_add_to_cart()

    @allure.title('Функциональность работы вкладки "Корзина"')
    def test_basketproduct_1_1(self, selenium):
        with allure.step('Зайти во вкладку "Корзина"'):
            cart_page = CartPage(selenium)
            cart_page.open_cart()
            cart_page.assert_name_cart()

    @allure.title('Проверка работы на увеличение количества пиццы "Как у бабушки"')
    def test_basketproduct_2_1(self, selenium):
        cart_page = CartPage(selenium)
        with allure.step('Нажать на поле с изменением количества пицц "Как у бабушки"'):
            cart_page.click_place()
        with allure.step('Ввести значение "2"'):
            cart_page.input_number()

    @allure.title('Проверка работы кнопки "Обновить корзину" во вкладке "Корзина"')
    def test_basketproduct_3_1(self, selenium):
        with allure.step('Нажать на кнопку "Обновить корзину"'):
            cart_page = CartPage(selenium)
            cart_page.click_in_button()

    @allure.title('Проверка на работоспособность удаления товара из корзины при помощи кнопки "крестик"')
    def test_basketproduct_4_1(self, selenium):
        with allure.step('Нажать на кнопку "крестик" к пицце "4 в 1"'):
            cart_page = CartPage(selenium)
            cart_page.delete_position()

    @allure.title('Проверка отображения подразделов "Меню"')
    def test_functiondesert_1_1(self, selenium):
        with allure.step('Навести курсор на вкладку "Меню"'):
            desert_page = DesertPage(selenium)
            desert_page.wait_for_dom_stable()
            desert_page.hover_menu()
        with allure.step('Навести курсор на селект "Десерты"'):
            desert_page.hover_desert()
        with allure.step('Нажать на селект "Десерты"'):
            desert_page.click_desert()

    @allure.title('Проверка работы фильтрации товаров по цене (ползунок) в подразделе "Десерты"')
    def test_functiondesert_3_1(self, selenium):
        with allure.step('Установить правый ползунок на отметке 135 рублей в подразделе "Фильтрация по цене" '):
            desert_page = DesertPage(selenium)
            desert_page.price_desert()

    @allure.title('Проверка работы кнопки "Применить" для применения фильтра по цене')
    def test_functiondesert_4_1(self, selenium):
        with allure.step('Нажать на кнопку "Применить"'):
            desert_page = DesertPage(selenium)
            desert_page.button_apply_desert()

    @allure.title('Добавление в корзину десерта "Морковный каприз" в подразделе "Десерты"')
    def test_choice_of_desert_1_1(self, selenium):
        with allure.step('Нажать на кнопку "В корзину" к десерту "Морковный каприз"'):
            desert_page = DesertPage(selenium)
            desert_page.button_cart_desert()
            desert_page.assert_cart_desert()

    @allure.title('Открытие вкладки "Корзина"')
    def test_funcorder_1_1(self, selenium):
        with allure.step('Зайти во вкладку "Корзина"'):
            cart_page = CartPage(selenium)
            cart_page.open_cart()
            cart_page.assert_name_cart()

    @allure.title('Проверка перехода к оформлению заказа')
    def test_funcorder_2_1(self, selenium):
        with allure.step('Нажать на кнопку "Перейти к оплате"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.open_payment()
            checkout_page.assert_payment()
            checkout_page.assert_kupon_auth()

    @allure.title('Проверка отображения вкладки "Мой аккаунт"')
    def test_account_registration_1_1(self, selenium):
        with allure.step('Зайти во вкладку "Мой аккаунт"'):
            my_account_page = MyAccountPage(selenium)
            my_account_page.button_my_account()

    @allure.title('Проверка отображения полей имя пользователя, адрес почты, пароль для регистрации')
    def test_account_registration_2_1(self, selenium):
        with allure.step('Нажать на кнопку "Зарегистрироваться"'):
            my_account_page = MyAccountPage(selenium)
            my_account_page.button_registration()

    @allure.title('Проверка ввода данных в полях имя пользователя, адрес почты, пароль для регистрации')
    def test_account_registration_3_1(self, selenium):
        my_account_page = MyAccountPage(selenium)
        name_input_reg = my_account_page.generate_login()
        mail_input_reg = my_account_page.generate_email()
        password_input_reg = my_account_page.generate_password()
        with allure.step(f'Ввести в поле "Имя пользователя" значение {name_input_reg}'):
            my_account_page.input_name_reg()
        with allure.step(f'Ввести в поле "Адрес почты" значение {mail_input_reg}'):
            my_account_page.input_mail_reg()
        with allure.step(f'Ввести в поле "Пароль" значение {password_input_reg}'):
            my_account_page.input_password_reg()

    @allure.title('Проверка успешной регистрации пользователя')
    def test_account_registration_4_1(self, selenium):
        with allure.step('Нажать на кнопку "Зарегистрироваться"'):
            my_account_page = MyAccountPage(selenium)
            my_account_page.button_registration()

    @allure.title('Валидация о регистрации аккаунта пользователя')
    def test_validation_account_1_1(self, selenium):
        with allure.step('Зайти во вкладку "Мой аккаунт"'):
            my_account_page = MyAccountPage(selenium)
            my_account_page.button_my_account()
            my_account_page.assert_menu_account()

    @allure.title('Проверка работы кнопки "Перейти к оплате" после выполнения регистрации')
    def test_funcorderreg_1_1(self, selenium):
        with allure.step('Зайти во вкладку "Корзина"'):
            cart_page = CartPage(selenium)
            cart_page.open_cart()
            cart_page.assert_name_cart()
        with allure.step('Нажать на кнопку "Перейти к оплате"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.open_payment()
            checkout_page.assert_payment()

    @allure.title('Ввод валидных имени и фамилии для оформления заказа')
    def test_enterdataorder_1_1(self, selenium):
        checkout_page = CheckoutPage(selenium)
        with allure.step(f'Ввести в поле "Имя" значение {FIRST_ORDER}'):
            checkout_page.first_input()
        with allure.step(f'Ввести в поле "Фамилия" значение {LAST_ORDER}'):
            checkout_page.last_input()

    @allure.title('Проверка выбора страны/региона для оформления заказа')
    def test_enterdataorder_2_1(self, selenium):
        with allure.step('Выбрать в поле "Страна / Регион" селект "Россия"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.country_input()

    @allure.title('Проверка ввода данных в адресе, областе, городе, почтовом индексе, телефоне для оформления заказа')
    def test_enterdataorder_3_1(self, selenium):
        checkout_page = CheckoutPage(selenium)
        with allure.step(f'Ввести в поле "Адрес" значение {STREET_ORDER}'):
            checkout_page.address_input()
        with allure.step(f'Ввести в поле "Город / Населенный пункт" значение {CITY_ORDER}'):
            checkout_page.city_input()
        with allure.step(f'Ввести в поле "Область" значение {STATE_ORDER}'):
            checkout_page.state_input()
        with allure.step(f'Ввести в поле "Почтовый индекс" значение {POSTCODE_ORDER}'):
            checkout_page.postcode_input()
        with allure.step(f'Ввести в поле "Телефон" значение {PHONE_ORDER}'):
            checkout_page.tel_input()

    @allure.title('Проверка ввода даты заказа')
    def test_enterdataorder_4_1(self, selenium):
        with allure.step('Выбрать в календаре "Дата заказа" значение "12.12.2025"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.date_input()

    @allure.title('Проверка на нажатие радиобаттона "Оплата при доставке"')
    def test_pressorder_1_1(self, selenium):
        with allure.step('Нажать на радиобаттон "Оплата при доставке"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.radiobutton()

    @allure.title('Проверка на нажатие чекбокса в соглашеннии о персональных данных')
    def test_pressorder_2_1(self, selenium):
        with allure.step('Нажать на чекбокс об ознакомлении соглашения о персональных данных'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.checkbox()

    @allure.title('Проверка перехода к информации об оформленном заказе')
    def test_pressorder_3_1(self, selenium):
        with allure.step('Нажать на кнопку "Оформить заказ"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.button_order()

    @allure.title('Проверка отображения информации раздела "Заказ получен"')
    def test_varorder_1_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Заказ получен"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.assert_order()

    @allure.title('Проверка отображения информации раздела "Детали заказа"')
    def test_varorder_2_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Детали заказа"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.asser_detail_order()

    @allure.title('Проверка отображения информации раздела "Адрес для отправки чека"')
    def test_varorder_3_1(self, selenium):
        with allure.step('Выполнить скролл до раздела "Адрес для отправки чека"'):
            checkout_page = CheckoutPage(selenium)
            checkout_page.assert_address()
