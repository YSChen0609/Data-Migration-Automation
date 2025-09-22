import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time


from selenium.webdriver.common.desired_capabilities import DesiredCapabilities


# Load environment variables from .env file
load_dotenv()

def get_credential(credential_name):
    """Get credential from environment variables"""
    credential = os.getenv(credential_name)
    
    if not credential:
        print(f"Warning: {credential_name} not found in environment variables")
        print("Please check your .env file")
        return None
    
    return credential


def test_setup_selenium():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    return driver

def login_to_old_system(driver):
    driver.get(get_credential("OLD_SYS_URL"))
    print(driver.title)
    print(driver.current_url)

    # locate login fields
    driver.find_element(By.NAME, "username").send_keys(get_credential("OLD_SYS_USERNAME"))
    driver.find_element(By.NAME, "password").send_keys(get_credential("OLD_SYS_PASSWORD"))
    
    # For dropdown selection, use Select class
    store_dropdown = Select(driver.find_element(By.ID, "store"))
    store_dropdown.select_by_index(0)
    
    driver.find_element(By.ID, "btnSubmit").click()
    time.sleep(5)

    driver.get("https://sofuya.demosilvermoon.com.tw/index")
    print(driver.title)
    print(driver.current_url)
    
    driver.quit()


def standalone_selenium():
    from selenium.webdriver.chrome.options import Options
    
    chrome_options = Options()
    # Remove headless mode to see the browser
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # Use environment variable for hub URL or default to localhost
    hub_url = os.getenv("SELENIUM_HUB_URL", "http://localhost:4444/wd/hub")
    
    driver = webdriver.Remote(
        command_executor=hub_url,
        options=chrome_options
    )

    # Perform your Selenium actions
    driver.get("http://www.google.com")
    print(f"Page title: {driver.title}")
    print(f"Current URL: {driver.current_url}")
    
    # Add some delay to see the browser in action
    time.sleep(5)
    
    # Close the browser session
    driver.quit()

if __name__ == "__main__":
    # Run the selenium test
    # driver_old = test_setup_selenium()
    # login_to_old_system(driver_old)
    standalone_selenium()