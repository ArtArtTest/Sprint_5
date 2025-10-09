import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *

class TestDesing:

    def test_buns_in_constructor(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        driver.find_element(*SAUCES_TAB).click()

        buns_tab = driver.find_element(*BUNS_TAB)
        buns_tab.click()
        assert "tab_tab_type_current__" in buns_tab.get_attribute("class")

    def test_sausec_in_constructor(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        sauces_tab = driver.find_element(*SAUCES_TAB)
        sauces_tab.click()
        assert "tab_tab_type_current__" in sauces_tab.get_attribute("class")
    
    def test_fillings_in_constructor(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        fillings_tab = driver.find_element(*FILLINGS_TAB)
        fillings_tab.click()
        assert "tab_tab_type_current__" in fillings_tab.get_attribute("class")
        


