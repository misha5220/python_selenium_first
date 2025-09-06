import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.home_page import Home_page
from pages.smartphones_page import Smartphones_page
from pages.login_page import Login_page
from pages.product_page import Product_page
from pages.cart_page import Cart_page


def test_stam(driver):
    # Инициализация главной страницы и открытие URL
    hp = Home_page(driver)
    hp.open_home_url()

    # Переход на страницу входа и авторизация
    hp.open_login_page()
    lp = Login_page(driver)
    lp.authorization()

    # После авторизации возвращаемся на главную страницу
    lp.open_home_page()

    # Переходим на страницу смартфонов и применяем фильтры
    hp.open_smartphones_page()
    sp = Smartphones_page(driver)
    sp.set_brand_filter()  # фильтруем по бренду
    """в большинстве случаев я избежал использования тайм слип через сейв клик и через вебдрайвер вейт, но тут не вышло,
     я поищу решениче чуть попозже, может проапгрейджу сейв клик и дам ем задачу кликнуть 
     и если что то не так то подождать 3 сек и еще раз) """
    time.sleep(2)  # пауза для загрузки результатов
    sp.set_price_filter()  # фильтр по цене
    time.sleep(2)
    sp.set_memory_filter()  # фильтр по объему памяти
    time.sleep(2)

    # Закрываем баннер с куки и еще один баннер
    sp.close_cookie_banner()

    # Открываем первый продукт из списка
    sp.open_first_product()
    pp = Product_page(driver)
    time.sleep(2)

    # Настройка страницы продукта
    pp.change_language()  # меняем язык страницы
    pp.change_count()  # меняем количество товара
    pp.check_brand_memory()  # проверяем соответствие бренда и памяти

    # Добавляем товар в корзину и переходим в корзину
    pp.add_and_move_to_cart()
    cart = Cart_page(driver)

    # Выбираем метод доставки
    cart.select_delivery_method()

    # Закомментировано, так как чекбоксы теперь выбранные по умолчанию
    # cart.tick_checkboxes()

    # Делаем скриншот корзины и проверяем URL
    cart.take_screenshot()
    cart.check_url()