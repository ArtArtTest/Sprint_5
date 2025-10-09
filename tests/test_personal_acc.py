import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *

class TestPersonalAcc:

    def test_navigate_to_personal_acc(self,driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_PERSONAL_ACC
        

    
    def test_navigate_to_personal_acc_and_to_main_by_logo(self,driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        
        driver.find_element(*HEAD_LOGO).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_navigate_to_personal_acc_and_to_main_by_conctructor(self,driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        
        driver.find_element(*CONSTRUCTION_LINK).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_logout_from_personal_acc(self,driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))

        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_LOGIN


    