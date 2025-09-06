import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Home_page(Base):

    url = 'https://ksp.co.il/web/'
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver

    # Locators
    CART_BTN="//button[@class='MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary button-0-3-82 muirtl-f9j014']"
    COMP_AND_SMARTPHONES_BUTTON = "//img[@id='categoryimage0']"
    SMARTPHONES_BUTTON = "//span[contains(text(),'טלפונים סלולרים')]"
    LOG_IN_BTN = "//button[@class='MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary button-0-3-74 muirtl-f9j014']"
    ACCOUNT_BUTTON = "//span[contains(text(),'אזור אישי')]"


    # Getters
    def get_checkout_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.CART_BTN))
        )
    def get_account_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.ACCOUNT_BUTTON))
        )
    def get_smartphones_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.SMARTPHONES_BUTTON))
        )
    def get_comp_and_smartphones_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.COMP_AND_SMARTPHONES_BUTTON))
        )

    def get_log_in_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.LOG_IN_BTN))
        )

    # Actions
    def open_login_page(self):
        self.get_log_in_btn().click()
        self.get_account_button().click()
    def open_smartphones_page(self):
        self.get_comp_and_smartphones_button().click()
        self.get_smartphones_button().click()
    def open_home_url(self):
        self.driver.get(self.url)
        self.driver.maximize_window()

