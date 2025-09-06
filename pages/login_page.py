from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Login_page(Base):

    email = "misha5220@yandex.ru"

    password = "X.q@SU8_r37.4g"

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver



    # Locators
    EMAIL_FIELD="//input[@name='email']"
    PASSWORD_FIELD="//input[@name='password']"
    LOGIN_BUTTON="//p[contains(text(),'התחברות באמצעות סיסמה')]"
    REVEAL_PASSWORD_BTN="//p[contains(text(),'המשך עם סיסמה')]"
    LOGO_KSP = "//img[@alt='KSP Logo']"


    # Getters
    def get_email_field(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.EMAIL_FIELD))
        )
    def get_password_field(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.PASSWORD_FIELD))
        )
    def get_login_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.LOGIN_BUTTON))
        )
    def get_reveal_login_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.REVEAL_PASSWORD_BTN))
        )
    def get_logo_btn(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.LOGO_KSP))
        )


    # Actions
    def authorization(self):
        self.get_reveal_login_btn().click()
        self.get_email_field().send_keys(self.email)
        self.get_password_field().send_keys(self.password)
        self.get_login_btn().click()

    def open_home_page(self):
        self.get_logo_btn().click()