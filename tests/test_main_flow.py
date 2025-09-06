import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.home_page import Home_page
from pages.smartphones_page import Smartphones_page
from pages.login_page import Login_page
from pages.product_page import Product_page
from pages.cart_page import Cart_page


def test_stam(driver):

    hp=Home_page(driver)
    hp.open_home_url()
    hp.open_login_page()
    lp=Login_page(driver)
    lp.authorization()
    lp.open_home_page()
    hp.open_smartphones_page()
    sp=Smartphones_page(driver)
    sp.set_brand_filter()
    time.sleep(2)
    sp.set_price_filter()
    time.sleep(2)
    sp.set_memory_filter()
    time.sleep(2)
    sp.close_cookie_banner()
    sp.open_first_product()
    pp = Product_page(driver)
    time.sleep(2)
    pp.change_language()
    pp.change_count()
    pp.check_brand_memory()
    pp.add_and_move_to_cart()
    cart=Cart_page(driver)
    cart.select_delivery_method()
    cart.tick_checkboxes()  #это дейстивие теперь ненужно так как они в какой то момент зменили 3 чекбокса на один выбранный поуполчению
    cart.take_screenshot()
    cart.check_url()