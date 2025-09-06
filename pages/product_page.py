import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Product_page(Base):

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver

    # Locators
    CART_BTN="//span[contains(text(),'Корзина')]"
    LANGUAGE_BTN = "//*[@data-testid='LanguageIcon']"
    RUS_BTN = "//span[contains(text(),'Русский')]"
    ATC_BTN = "//button[contains(text(),'Добавить в корзину')]"
    MOVE_CART_BTN = "//button[contains(text(),'Перейти в корзину')]"
    QUANTITY = "(//div[contains(@class,'quantity')])[1]"
    ADD_COUNT = "(//*[@data-testid='AddIcon'])[1]"
    REMOVE_COUNT = "(//*[@data-testid='RemoveIcon'])[1]"
    TITLE_SMARTPHONE="//h1[contains(@aria-label, 'Samsung')]/span"


    # Getters
    def get_checkout_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.CART_BTN))
        )
    def get_language_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.LANGUAGE_BTN))
        )
    def get_russian_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.RUS_BTN))
        )
    def get_plus_count_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.ADD_COUNT))
        )

    def get_minus_count_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.REMOVE_COUNT))
        )
    def get_title(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.TITLE_SMARTPHONE))
        )
    def get_atc(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.ATC_BTN))
        )
    def get_move_mtc(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.MOVE_CART_BTN))
        )

    def get_quatity(self):
        element = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.QUANTITY))
        )
        return element.text



    # Actions
    def change_language(self):
        self.get_language_button().click()
        self.get_russian_button().click()
        print("Язык поменян на русский")

    def change_count(self):
        self.click_with_retry(self.ADD_COUNT)
        self.click_with_retry(self.ADD_COUNT)
        self.click_with_retry(self.ADD_COUNT)
        self.click_with_retry(self.REMOVE_COUNT)
        assert self.get_quatity() == "3"
        print("quantity is correct!")

    def check_brand_memory(self):
        element=self.get_title()
        text=element.text
        print("text = " + text)
        assert "Samsung" in text
        print("the brand is correct")
        assert "256" in text
        print("the Memory is correct")


    def add_and_move_to_cart(self):
        self.get_atc().click()
        self.get_move_mtc().click()




