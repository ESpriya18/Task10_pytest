from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

page_content = driver.page_source

with open("webpage_task_10.txt", "w", encoding="utf-8") as file:
    file.write(page_content)

driver.close()

print("Webpage content has been saved to webpage_task_10.txt")
