from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

current_url = driver.current_url

print("The current URL of the webpage is:", current_url)

driver.close()
