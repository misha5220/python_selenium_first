import time

from selenium import webdriver
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

from base.base_class import Base


class Cart_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    PICKUP_BUTTON = "//span[contains(text(),'Самовывоз из филиала')]"
    CHOOSE_BUTTON = "//button[contains(text(),'Выбрать филиал')]"
    CHECKBOXES = "//span[contains(text(),'Я согласен')]"
    LOADER = "//*[@role='progressbar']"

    # Getters
    def get_pickup_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.PICKUP_BUTTON))
        )

    def get_pickup_snif_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.CHOOSE_BUTTON))
        )

    def get_loader(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.LOADER))
        )

    def get_checkboxes(self):
        try:
            return WebDriverWait(self.driver, 5).until(
                EC.presence_of_all_elements_located((By.XPATH, self.CHECKBOXES)))
        except:
            return

    # Actions

    def select_delivery_method(self):
        self.get_pickup_btn().click()
        self.get_pickup_snif_btn().click()
        print("Выбран способ доставки")

    def tick_checkboxes(self):
        WebDriverWait(self.driver, 30).until(EC.invisibility_of_element(self.get_loader()))
        checkboxes = self.get_checkboxes()
        if checkboxes:
            for checkbox in checkboxes:
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkbox)
                checkbox.click()
            print("Все чекбоксы помечены")
        else:
            print("Чекбоксы испарились")

    def check_url(self):
        self.assert_url("https://ksp.co.il/web/cart")
