# Python Selenium Login Test

## **Project Overview**

This is an automated test for verifying the login functionality on a website using **Python**, **Selenium**, and **Pytest**.

**Test Scenario:**

* Open login page
* Enter username and password
* Verify successful login

---

## **Requirements**

* Python 3.9+
* Chrome browser and **ChromeDriver** (added to PATH)
* Python packages:

```bash
pip install selenium pytest
```

---

## **Test Script (`test_login.py`)**

```python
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
```

---

## **How to Run**

```bash
pytest -v test_login.py
```

---

## **Expected Result**

* Login page opens
* Username and password are entered
* Success message appears (`Welcome`)
* Test passes without errors

