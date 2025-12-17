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
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login():
    driver = webdriver.Chrome()
    
    try:
        # Open login page
        driver.get("https://example.com/login")
        
        # Enter credentials
        driver.find_element(By.ID, "username").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("123")
        driver.find_element(By.ID, "submit").click()
        
        # Wait for element after login
        success_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "flash"))
        )
        
        # Assertion
        assert "Welcome" in success_message.text
    finally:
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

