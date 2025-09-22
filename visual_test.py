import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def visual_selenium_test():
    """Test function to demonstrate visual browser automation"""
    
    chrome_options = Options()
    # Keep browser visible (not headless)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # Use environment variable for hub URL or default to localhost
    hub_url = os.getenv("SELENIUM_HUB_URL", "http://localhost:4444/wd/hub")
    
    print(f"Connecting to Selenium Hub: {hub_url}")
    
    driver = webdriver.Remote(
        command_executor=hub_url,
        options=chrome_options
    )

    try:
        # Test 1: Google Search
        print("Test 1: Navigating to Google...")
        driver.get("https://www.google.com")
        print(f"Page title: {driver.title}")
        print(f"Current URL: {driver.current_url}")
        time.sleep(3)
        
        # Test 2: Search for something
        print("Test 2: Performing a search...")
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Selenium automation")
        search_box.submit()
        time.sleep(3)
        
        print(f"Search results page title: {driver.title}")
        
        # Test 3: Navigate to another site
        print("Test 3: Navigating to GitHub...")
        driver.get("https://github.com")
        print(f"GitHub page title: {driver.title}")
        time.sleep(3)
        
        print("All tests completed! Check the VNC viewer to see the browser in action.")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        
    finally:
        # Keep browser open for a bit so you can see it
        print("Keeping browser open for 10 seconds so you can see it...")
        time.sleep(10)
        driver.quit()

if __name__ == "__main__":
    visual_selenium_test()
