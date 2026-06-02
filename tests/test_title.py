from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

title = driver.title

print("The title of the webpage is:", title)

driver.close()
