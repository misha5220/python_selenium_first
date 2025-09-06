import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

from base.base_class import Base


class Smartphones_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    BRAND_FILTER = "//p[contains(text(),'יצרן')]"
    SAMSUNG_CHECKBOX = "//div[contains(text(),'Samsung')]"

    MEMORY_Filter = "//p[contains(text(),'נפח אחסון')]"
    MEMORY_CHECKBOX = "//div[contains(text(),'256GB')]"

    SLIDER_THUMB_END = "//*[@class='base-Slider-thumb'][2]"
    SLIDER_THUMB_START = "//*[@class='base-Slider-thumb'][1]"
    PRICE_FILTER_BUTTON = "//button[contains(text(),'סינון לפי מחיר')]"

    FIRST_SMARTPHONE = "(//a[contains(@class, 'productTitle')])[1]"

    COOKIE_CONSENT = "//button[contains(text(),'קראתי')]"
    CLOSE_BANNER = "//*[@data-testid='CloseIcon']"

    # Getters
    def get_brand_filter(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.BRAND_FILTER))
        )

    def get_samsung_checkbox(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.SAMSUNG_CHECKBOX))
        )

    def get_memory_filter(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.MEMORY_Filter))
        )

    def get_256gb_checkbox(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.MEMORY_CHECKBOX))
        )

    def get_slider_thumb_start(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.SLIDER_THUMB_START))
        )

    def get_slider_thumb_end(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.SLIDER_THUMB_END))
        )

    def get_price_filter_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.PRICE_FILTER_BUTTON))
        )

    def get_first_smartphone(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.FIRST_SMARTPHONE))
        )

    def wait_products_filtered(self, brand="Samsung"):
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(
                (By.XPATH, f"//a[contains(@class,'productTitle') and contains(text(),'{brand}')]"))
        )

    def get_cm_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.COOKIE_CONSENT))
        )
    def get_close_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.CLOSE_BANNER))
        )
    # Actions
    def set_brand_filter(self):
        self.get_brand_filter().click()
        self.get_samsung_checkbox().click()
        print("Смартфоны отфильтрованы по бредну Самсунг")

    def close_cookie_banner(self):
        self.get_cm_btn().click()
        self.get_close_btn().click()
        print("Куки баннер закрыт")
    def set_memory_filter(self):
        self.click_with_retry(self.MEMORY_Filter)
        self.get_256gb_checkbox().click()
        print("Фильтр памяти установлен - 256ГБ")

    def set_price_filter(self):
        acton = ActionChains(self.driver)
        acton.click_and_hold(self.get_slider_thumb_start()).move_by_offset(-50, 0).release().perform()
        acton.click_and_hold(self.get_slider_thumb_end()).move_by_offset(50, 0).release().perform()
        self.get_price_filter_btn().click()
        print("Фильтр цены установлен")

    def open_first_product(self):
        self.click_with_retry(self.FIRST_SMARTPHONE)
        print("Выбран первый смарфтон из выборки")
        # action = ActionChains(self.driver)
        # time.sleep(4)
        # action.click(self.get_first_smartphone()).click()