from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
# Connect to the Chrome browser in the Docker container
driver = webdriver.Remote(
    command_executor="http://localhost:4444/wd/hub",
    desired_capabilities=DesiredCapabilities.CHROME
)
# Perform your Selenium actions
driver.get("http://www.google.com")
print(driver.title)
# Close the browser session
driver.quit()


# docker run -d -p 4444:4444 -p 7900:7900 --shm-size="2g" selenium/standalone-chrome:latest