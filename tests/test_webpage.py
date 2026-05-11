import pytest
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By

# Configure logging so messages appear in pytest HTML report
logging.basicConfig(level=logging.INFO)

# --- Title Tests ---
def test_title_positive():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    actual_title = driver.title
    logging.info(f"[POSITIVE] Expected 'Swag Labs', got '{actual_title}'")
    assert actual_title == "Swag Labs"
    driver.close()

def test_title_negative():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    actual_title = driver.title
    logging.info(f"[NEGATIVE] Expected wrong title, got '{actual_title}'")
    assert actual_title == "Sauce Demo"
    driver.close()

# --- Homepage URL Tests ---
def test_homepage_url_positive():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    actual_url = driver.current_url
    logging.info(f"[POSITIVE] Homepage URL is '{actual_url}'")
    assert actual_url == "https://www.saucedemo.com/"
    driver.close()

def test_homepage_url_negative():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    actual_url = driver.current_url
    logging.info(f"[NEGATIVE] Expected wrong URL, got '{actual_url}'")
    assert actual_url == "https://www.saucedemo.com/home"
    driver.close()

# --- Dashboard URL Tests ---
def test_dashboard_url_positive():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    actual_url = driver.current_url
    logging.info(f"[POSITIVE] Dashboard URL after login: '{actual_url}'")
    assert actual_url == "https://www.saucedemo.com/inventory.html"
    driver.close()

def test_dashboard_url_negative():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    actual_url = driver.current_url
    logging.info(f"[NEGATIVE] Dashboard URL with wrong creds: '{actual_url}'")
    assert actual_url == "https://www.saucedemo.com/inventory.html"
    driver.close()
