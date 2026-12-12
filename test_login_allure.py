import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="function")
def test_setup():
    """Setup and teardown for browser"""
    global driver
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature("User Authentication")
@allure.story("Login Functionality")
@allure.title("Test successful login with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_success(test_setup):
    """Test login with valid username and password"""
    
    with allure.step("Navigate to login page"):
        driver.get("https://practicetestautomation.com/practice-test-login/")
        allure.attach(driver.get_screenshot_as_png(), name="Login Page", attachment_type=allure.attachment_type.PNG)
    
    with allure.step("Enter username"):
        username = driver.find_element(By.ID, "username")
        username.send_keys("student")
    
    with allure.step("Enter password"):
        password = driver.find_element(By.ID, "password")
        password.send_keys("Password123")
    
    with allure.step("Click login button"):
        login_btn = driver.find_element(By.ID, "submit")
        login_btn.click()
    
    with allure.step("Verify successful login"):
        wait = WebDriverWait(driver, 10)
        success_msg = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "post-title")))
        
        assert success_msg.is_displayed(), "Success message should be displayed"
        assert "Logged In Successfully" in success_msg.text, "Success message text should match"
        
        allure.attach(driver.get_screenshot_as_png(), name="Successful Login", attachment_type=allure.attachment_type.PNG)
        allure.attach(f"Success message: {success_msg.text}", name="Success Message", attachment_type=allure.attachment_type.TEXT)


@allure.feature("User Authentication")
@allure.story("Login Functionality")
@allure.title("Test login with invalid username")
@allure.severity(allure.severity_level.NORMAL)
def test_login_invalid_username(test_setup):
    """Test login with invalid username"""
    driver = test_setup
    
    with allure.step("Navigate to login page"):
        driver.get("https://practicetestautomation.com/practice-test-login/")
    
    with allure.step("Enter invalid username"):
        username = driver.find_element(By.ID, "username")
        username.send_keys("invaliduser")
    
    with allure.step("Enter password"):
        password = driver.find_element(By.ID, "password")
        password.send_keys("Password123")
    
    with allure.step("Click login button"):
        login_btn = driver.find_element(By.ID, "submit")
        login_btn.click()
    
    with allure.step("Verify error message"):
        wait = WebDriverWait(driver, 10)
        error_msg = wait.until(EC.visibility_of_element_located((By.ID, "error")))
        
        assert "Your username is invalid!" in error_msg.text, "Error message should indicate invalid username"
        
        allure.attach(driver.get_screenshot_as_png(), name="Error Screenshot", attachment_type=allure.attachment_type.PNG)
        allure.attach(f"Error message: {error_msg.text}", name="Error Message", attachment_type=allure.attachment_type.TEXT)


@allure.feature("User Authentication")
@allure.story("Login Functionality")
@allure.title("Test login with invalid password")
@allure.severity(allure.severity_level.NORMAL)
def test_login_invalid_password(test_setup):
    """Test login with invalid password"""
    driver = test_setup
    
    with allure.step("Navigate to login page"):
        driver.get("https://practicetestautomation.com/practice-test-login/")
    
    with allure.step("Enter valid username"):
        username = driver.find_element(By.ID, "username")
        username.send_keys("student")
    
    with allure.step("Enter invalid password"):
        password = driver.find_element(By.ID, "password")
        password.send_keys("wrongpassword")
    
    with allure.step("Click login button"):
        login_btn = driver.find_element(By.ID, "submit")
        login_btn.click()
    
    with allure.step("Verify error message"):
        wait = WebDriverWait(driver, 10)
        error_msg = wait.until(EC.visibility_of_element_located((By.ID, "error")))
        
        assert "Your password is invalid!" in error_msg.text, "Error message should indicate invalid password"
        
        allure.attach(driver.get_screenshot_as_png(), name="Error Screenshot", attachment_type=allure.attachment_type.PNG)