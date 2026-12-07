
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")

    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Locate the header section
    header = wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "header"))
    )

    # Capture only the header
    header.screenshot("header_screenshot.png")

    print("Header screenshot saved successfully.")

finally:
    driver.quit()
time.sleep(5)