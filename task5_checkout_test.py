from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Launch browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open website
driver.get("https://automationexercise.com/")

# Maximize browser
driver.maximize_window()

time.sleep(3)

# Click first product "Add to cart"
driver.find_element(By.XPATH, "(//a[contains(text(),'Add to cart')])[1]").click()

time.sleep(3)

# Click "View Cart"
driver.find_element(By.XPATH, "//u[contains(text(),'View Cart')]").click()

time.sleep(3)

# Verify cart page
cart_text = driver.find_element(By.XPATH, "//li[contains(text(),'Shopping Cart')]").text

print("✅ Cart Opened Successfully ")

time.sleep(5)

# Close browser
driver.quit()