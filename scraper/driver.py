from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


from seleniumbase import Driver

def get_driver():
    driver = Driver(
        uc=True,
        headless=False
    )

    return driver