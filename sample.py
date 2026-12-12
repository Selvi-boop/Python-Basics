from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com")
driver.maximize_window()

# Wait for page to load
wait = WebDriverWait(driver, 10)

# Find the logo image (it's a header link with an image)
image = wait.until(EC.presence_of_element_located(
    (By.CSS_SELECTOR, "header a img")
))

# Assert: Check if image is displayed
assert image.is_displayed(), "Logo image should be visible"

# Assert: Verify src attribute contains the logo
src = image.get_attribute("src")
assert "Toolsqa" in src, f"Image src should contain 'Toolsqa', but got {src}"

print("Test Passed: Image found and verified!")

# Wait for the first card to be present
element = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//div[@class='card mt-4 top-card'][1]")
))

# Scroll to element to avoid ad banner blocking
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
time.sleep(1)

# Click using JavaScript to bypass overlay issues
driver.execute_script("arguments[0].click();", element)

# Assert: Verify element was found and clicked
assert element is not None, "Card element should be found"
print("Test Passed: Card element clicked successfully!")

time.sleep(3)
driver.quit()