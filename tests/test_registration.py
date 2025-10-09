import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *
from generation_ep import generate_email 

class TestRegistration:
    def test_successful_registration(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_BUTTON))
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.VALID_PASSWORD)
        driver.find_element(*REG_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_LOGIN

    def test_registration_with_existing_email_fails(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_BUTTON))
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.ANOTHER_PASSWORD)
        driver.find_element(*REG_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MESSAGE))
        
        error_elements = driver.find_elements(*ERROR_MESSAGE)
        assert len(error_elements) > 0 

    def test_registration_without_email_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_BUTTON))
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.VALID_PASSWORD)
        driver.find_element(*REG_SUBMIT_BUTTON).click()
        
        assert driver.current_url != Data.STELLAR_BURGERS_LOGIN

    def test_registration_without_password_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_BUTTON)) 
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*REG_SUBMIT_BUTTON).click()
        
        assert driver.current_url != Data.STELLAR_BURGERS_LOGIN

    def test_registration_with_invalid_password_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MAIN_LOGIN_BUTTON))
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_LINK))
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(REG_SUBMIT_BUTTON))
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.INVALID_PASSWORD)
        
        driver.find_element(*REG_SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MESSAGE))

        error_elements = driver.find_elements(*ERROR_MESSAGE)
        assert len(error_elements) > 0 
