from selenium import webdriver
import time

# 1. Launch Chrome using Selenium
driver = webdriver.Chrome()
# 2. Open first website
driver.get("https://www.google.com")
print("Website 1:")
print("Title:", driver.title)
print("URL:", driver.current_url)
# 3. Open second website
driver.get("https://www.wikipedia.org")
print("\nWebsite 2:")
print("Title:", driver.title)
print("URL:", driver.current_url)
# 4. Open third website
driver.get("https://www.youtube.com")
print("\nWebsite 3:")
print("Title:", driver.title)
print("URL:", driver.current_url)
# 5. Use back() twice
driver.back()
driver.back()
print("\nAfter going back twice:")
print("Current Page Title:", driver.title)
# 6. Use forward() once
driver.forward()
print("\nAfter going forward once:")
print("Current Page Title:", driver.title)
# 7. Close browser
time.sleep(6)
driver.quit()
