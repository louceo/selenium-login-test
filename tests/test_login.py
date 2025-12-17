from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login():
    # init and open browser
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # open url
        driver.get("https://the-internet.herokuapp.com/login")

        # wait for username 
        username = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'username')))

        # find password and login button 
        password = driver.find_element(By.ID, 'password')
        login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]') 

        # send data to form
        username.send_keys('tomsmith')
        password.send_keys('SuperSecretPassword!')

        # click login button
        login_button.click()

        # check result 
        success_message = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'flash')))
        assert 'You logged into a secure area!' in success_message.text


    finally:
        # close browser
        driver.quit()