import datetime
import time

from selenium.common import TimeoutException, NoSuchElementException, StaleElementReferenceException, \
    ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Base():

    def __init__(self, driver):
        self.driver = driver

    # method get current URL



    def assert_url(self, result):
        get_url = self.driver.current_url
        assert get_url == result
        print("The expected URL opened")

    # method take screenshot
    def take_screenshot(self):
        now_date = datetime.datetime.today().strftime("%Y.%m.%d.%H.%M.%S")
        name_screenshot = 'screenshot' + now_date + '.png'
        self.driver.save_screenshot(
            f"C:\\Users\\Mikhail.Alkhasov\\PycharmProjects\\finalProject - Copy\\screen\\{name_screenshot}")


    def click_with_retry(self, locator, retries=3):
        for i in range(retries):
            try:
                el = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, locator))
                )
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
                #self.driver.execute_script("window.scrollBy(0,100)", "")
                el.click()
                return
            except StaleElementReferenceException:
                time.sleep(1)
                if i == retries - 1:
                    raise

