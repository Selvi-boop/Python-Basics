from selenium import webdriver
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver= webdriver.Chrome()

driver.get("https://google.com")
driver.maximize_window()
time.sleep(3)
Google_search= driver.find_element(By.CSS_SELECTOR,"#APjFqb")
Google_search.send_keys("Automation testing")
time.sleep(3)
Google_search.send_keys(Keys.ENTER)
time.sleep(10)
"""find_word= driver.find_element(By.XPATH,"//span[normalize-space()='All']")
assert find_word.text =="ALL" """
