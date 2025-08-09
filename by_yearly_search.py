from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains

import time
import os
import json
import subprocess
import psutil

# Link List
# 2025
LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDI1XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDI1LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjVcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDI1LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyNS0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyNS0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2024
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDI0XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDI0LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjRcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDI0LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyNC0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyNC0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2023
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDIzXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDIzLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjNcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDIzLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyMy0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyMy0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2022
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDIyXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDIyLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjJcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDIyLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyMi0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyMi0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2021
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDIxXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDIxLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjFcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDIxLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyMS0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyMS0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2020
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDIwXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDIwLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMjBcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDIwLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAyMC0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAyMC0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2019
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE5XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE5LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTlcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE5LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxOS0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxOS0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2018
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE4XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE4LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMThcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE4LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxOC0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxOC0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2017
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE3XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE3LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTdcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE3LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxNy0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxNy0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2016
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE2XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE2LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTZcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE2LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxNi0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxNi0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2015
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE1XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE1LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTVcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE1LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxNS0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxNS0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2014
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDE0XFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDE0LTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTRcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDE0LTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxNC0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxNC0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2013
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDEzXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDEzLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTNcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDEzLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxMy0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxMy0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2012
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDEyXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDEyLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTJcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDEyLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxMi0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxMi0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2011
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDExXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDExLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTFcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDExLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxMS0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxMS0xMi0zMVxcXCJ9XCJ9In0%3D"
# 2010
# LINK = "https://www.facebook.com/profile/100053320962436/search?q=banjir&filters=eyJycF9jcmVhdGlvbl90aW1lOjAiOiJ7XCJuYW1lXCI6XCJjcmVhdGlvbl90aW1lXCIsXCJhcmdzXCI6XCJ7XFxcInN0YXJ0X3llYXJcXFwiOlxcXCIyMDEwXFxcIixcXFwic3RhcnRfbW9udGhcXFwiOlxcXCIyMDEwLTFcXFwiLFxcXCJlbmRfeWVhclxcXCI6XFxcIjIwMTBcXFwiLFxcXCJlbmRfbW9udGhcXFwiOlxcXCIyMDEwLTEyXFxcIixcXFwic3RhcnRfZGF5XFxcIjpcXFwiMjAxMC0xLTFcXFwiLFxcXCJlbmRfZGF5XFxcIjpcXFwiMjAxMC0xMi0zMVxcXCJ9XCJ9In0%3D"



flood_output_dir = os.path.join(os.path.dirname(__file__), "output_banjir")
os.makedirs(flood_output_dir, exist_ok=True)

output_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_dir, exist_ok=True)

error_log_path = os.path.join(os.path.dirname(__file__), "error.txt")

# Add functions to save and load the current index
def save_current_index(index):
    state_file = os.path.join(os.path.dirname(__file__), "scrape_state.json")
    # with open(state_file, 'w') as f:
    #     json.dump({"last_index": index}, f)
    print(f"Saved current index: {index}")

def load_last_index():
    state_file = os.path.join(os.path.dirname(__file__), "scrape_state.json")
    if os.path.exists(state_file):
        with open(state_file, 'r') as f:
            data = json.load(f)
            last_index = data.get("last_index", 3000)
            restart_index = max(1, last_index - 50)  # Start 50 posts back, but not below 1
            print(f"Loaded last index: {last_index}, restarting from index: {restart_index}")
            return restart_index
    return False  # Default starting index if no saved state

def error_recov(error_msg):
    global i, actual_index, driver, base_selector, error_log_path
    print(error_msg)
    with open(error_log_path, 'a', encoding='utf-8') as error_file:
        error_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {error_msg}\n")
    
    # Scroll up by 2000 pixels
    driver.execute_script("window.scrollBy(0, -10000);")
    time.sleep(1)
    
    # Slowly scroll down to find the element
    found = False
    scroll_attempts = 0
    max_attempts = 30  # Will scroll ~30000px in total (30 * 1000px)

    while not found and scroll_attempts < max_attempts:
        # Scroll down by 1000px
        driver.execute_script("window.scrollBy(0, 1000);")
        time.sleep(0.5)  # Wait for content to load
        
        try:
            # Try to find the element again
            selector = base_selector.format(i)
            element = driver.find_element(By.CSS_SELECTOR, selector)
            found = True
            print(f"Item {actual_index}: Element found after recovery scrolling!")
            
            # Continue with processing this element
            # We need to go back to the main try block logic, but since we can't easily do that,
            # we'll just continue to the next iteration
            break
            
        except NoSuchElementException:
            scroll_attempts += 1
    
    if not found:
        error_msg = f"Item {actual_index}: ELEMENT NOT FOUND after scroll recovery attempt"
        print(error_msg)
        driver.execute_script("window.scrollBy(0, -30000);")
        with open(error_log_path, 'a', encoding='utf-8') as error_file:
            error_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {error_msg}\n")
    
    time.sleep(2)

# Main function to run the scraper
def run_scraper():
    global driver, i, actual_index, start_index, base_selector, flood_output_dir, output_dir

    # Set up Chrome options
    chrome_options = Options()
    # Use your existing Chrome profile to avoid signing in again
    chrome_options.add_argument("--user-data-dir=C:\\SeleniumChromeProfile")
    chrome_options.add_argument("--profile-directory=Default")
    # Uncomment the line below if you want to run Chrome in headless mode (without GUI)
    # chrome_options.add_argument("--window-size=1920,1080")
    # chrome_options.add_argument('--ignore-certificate-errors')
    # chrome_options.add_argument('--allow-running-insecure-content')
    # chrome_options.add_argument("--headless")

    # Disable GPU hardware acceleration
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--blink-settings=imagesEnabled=false")
    chrome_options.add_experimental_option(
    "prefs", {"profile.managed_default_content_settings.images": 2}
    )

    # Set up ChromeDriver service
    # Get the path to the chromedriver.exe
    chromedriver_path = os.path.join(os.path.dirname(__file__), "chromedriver-win64", "chromedriver.exe")
    service = Service(chromedriver_path)

    # chrome_options.binary_location = "chrome-win64-120\\chrome.exe"

    # Initialize the Chrome driver
    driver = webdriver.Chrome(service=service, options=chrome_options)
    # driver = webdriver.Chrome(options=chrome_options)

    # Navigate to a website (Google as an example)
    print("Opening Facebook...")
    driver.get(LINK)
    
    # Wait for page to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    time.sleep(2)  # Additional wait to ensure page is fully loaded
    
    # Base CSS selector pattern
    base_selector = "body > div:nth-child(7) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child({}) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1)"
    date_selector = "/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div[2]/div/div/div/div/div/div[{}]/div/div/div/div/div/div/div/div/div/div/div/div/div[13]/div/div/div[2]/div/div[2]/div/div[2]/span/div/span[1]/span/span/a"
    parent_selector = ".x9f619.x193iq5w.x1miatn0.xsfy40s.x1gan7if.x1mfogq2"

    # ======================================================================
    # ========================== Load LAST Index ===========================
    # ======================================================================

    start_index = load_last_index()
    if start_index:
        MAX_CARDS = 2000000000
        DELETE_COUNT = 1500000000
        
        print(f"Fast-forwarding to index {start_index}...")
        actual_index = 0
        i = 0
        try:
            parent_element = driver.find_element(By.CSS_SELECTOR, parent_selector)
            child_count = 0
            last_child = 0
            done = False
            while actual_index < start_index:
                # Load 50+ cards
                while child_count < MAX_CARDS:
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    child_count = driver.execute_script("return arguments[0].childElementCount;", parent_element)
                    # time.sleep(.1)  # Wait for the page to load more content

                    if (actual_index + child_count - last_child) > start_index:
                        done = True
                        break
                
                # Update
                child_count = driver.execute_script("return arguments[0].childElementCount;", parent_element)
                actual_index += child_count - last_child
                i += child_count - last_child

                if done:
                    break

                last_child = child_count - DELETE_COUNT

                # Delete the first 30 cards
                print("Deleting...")
                if i >= MAX_CARDS:
                    # Delete the first 30 cards
                    parent_element = driver.find_element(By.CSS_SELECTOR, parent_selector)
                    for _ in range(DELETE_COUNT):
                        try:
                            driver.execute_script("""
                            var parent = arguments[0];
                            if (parent.children.length > 2) {
                                parent.removeChild(parent.children[2]);
                            }
                            """, parent_element)
                        except Exception as e:
                            print(f"Error removing child: {e}")
                            break
                        # time.sleep(.1)  # Wait for the DOM to update
                    time.sleep(1)  # Wait for the DOM to update
                    print(f"Removed first {DELETE_COUNT} children from parent element.")
                    i -= DELETE_COUNT

                child_count = driver.execute_script("return arguments[0].childElementCount;", parent_element)
                print(f"Fast-forwarded to index {start_index}. Current index: {actual_index}, i: {i}")

        except NoSuchElementException:
            error_msg = "Parent element not found, waiting for page to load..."
            print(error_msg)
            raise NoSuchElementException(error_msg)

    # ======================================================================
    # ======================== Main scraping logic =========================
    # ======================================================================
    try:
        while True:
            try:
                # Save current index periodically
                if actual_index % 20 == 0:
                    save_current_index(actual_index)

                selector = base_selector.format(i)
                date_selector_formatted = date_selector.format(i)
                filename = f"{actual_index}.txt"
                        
                # Try to find the element
                element = driver.find_element(By.CSS_SELECTOR, selector)

                # Hover using mouse to date_selector, wait for 1 second, then get the date from XPath //*[@id="mount_0_0_6Q"]/div/div[1]/div/div[3]/div/div/div[2]/div
                date_text = "Date not found"
                try:
                    date_element = driver.find_element(By.XPATH, date_selector_formatted)
                    actions = ActionChains(driver)
                    actions.move_to_element(date_element).perform()
                    
                    time.sleep(1)  # Wait for date tooltip to appear
                    
                    # Try to get the date from the tooltip
                    try:
                        # First try with the specific XPath
                        date_tooltip = driver.find_element(By.XPATH, '/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[2]')
                        date_text = date_tooltip.text.strip()
                    except NoSuchElementException:
                        # If that fails, try a more general approach to find tooltip content
                        date_tooltip = driver.find_element(By.XPATH, "//div[@role='tooltip']")
                        date_text = date_tooltip.text.strip()
                    
                    print(f"Item {actual_index}: Found date: {date_text}")
                except Exception as e:
                    print(f"Item {actual_index}: Could not extract date: {e}")

                # Scroll to element (again, to ensure it's visible after hovering)
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

                # Click "Lihat selengkapnya" here
                try:
                    # Look for "Lihat selengkapnya" button within the current element
                    see_more_button = element.find_element(By.XPATH, ".//div[contains(text(), 'Lihat selengkapnya') or contains(text(), 'See more')]")
                    driver.execute_script("arguments[0].click();", see_more_button)
                    print(f"Item {actual_index}: Clicked 'Lihat selengkapnya' button")
                except NoSuchElementException:
                    print(f"Item {actual_index}: No 'Lihat selengkapnya' button found")

                # Scroll to element
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

                # Wait a bit for any dynamic content to load
                time.sleep(1)

                # ===================================== Get the text content =====================================
                text_content = element.text.strip()
                # print(f"Item {i}: Text content is '{text_content}'")

                # ===================================== Try to get the post link =====================================
                post_link = "Link not found"
                try:
                    # Look for a link element within the post (Facebook posts usually have timestamp links)
                    link_element = element.find_element(By.XPATH, ".//a[contains(@href, '/posts/') or contains(@href, '/permalink/')]")
                    post_link = link_element.get_attribute('href')
                except NoSuchElementException:
                    # Alternative: try to find any link in the post
                    try:
                        link_element = element.find_element(By.XPATH, ".//a[@href]")
                        href = link_element.get_attribute('href')
                        if 'facebook.com' in href:
                            post_link = href
                    except NoSuchElementException:
                        # If direct link extraction fails, try clicking Bagikan button
                        try:
                            share_button = element.find_element(By.XPATH, ".//div[contains(text(), 'Bagikan') or contains(text(), 'Share')]")
                            driver.execute_script("arguments[0].click();", share_button)
                            time.sleep(1)
                            
                            copy_link_button = driver.find_element(By.XPATH, "//div[contains(text(), 'Salin tautan') or contains(text(), 'Copy link')]")
                            driver.execute_script("arguments[0].click();", copy_link_button)
                            time.sleep(0.5)
                            
                            # Close the share menu by pressing Escape or clicking elsewhere
                            driver.execute_script("document.body.click();")
                            time.sleep(0.5)
                        except Exception:
                            pass
                content = f"POST LINK: {post_link}\nDATE: {date_text}\n\n{text_content}"

                # Flood-related keywords
                flood_keywords = ['banjir', 'BANJIR', 'flood', 'FLOOD', 'Banjir', 'Flood', 'genangan', 'kebanjiran', 'terendam']
                is_flood_related = any(keyword.lower() in text_content.lower() for keyword in flood_keywords)
                
                # Save
                if is_flood_related:
                    flood_filepath = os.path.join(flood_output_dir, filename)
                    
                    with open(flood_filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                else:
                    filepath = os.path.join(output_dir, filename)

                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                

                
                # =====================================================
                #                   Memory management
                # =====================================================
                MAX_CARDS = 200000000
                DELETE_COUNT = 150000000

                if i >= MAX_CARDS:
                    print("Deleting...")
                    # Delete the first 30 cards
                    parent_element = driver.find_element(By.CSS_SELECTOR, parent_selector)
                    for _ in range(DELETE_COUNT):
                        try:
                            driver.execute_script("""
                            var parent = arguments[0];
                            if (parent.children.length > 2) {
                                parent.removeChild(parent.children[2]);
                            }
                            """, parent_element)
                        except Exception as e:
                            print(f"Error removing child: {e}")
                            break
                        time.sleep(.1)  # Wait for the DOM to update
                    time.sleep(1)  # Wait for the DOM to update
                    print(f"Removed first {DELETE_COUNT} children from parent element.")
                    i -= DELETE_COUNT

                # input("Press Enter to continue...")

                i += 1
                actual_index += 1

            except NoSuchElementException:
                error_msg = f"Item {actual_index}: ELEMENT NOT FOUND - Attempting recovery..."
                error_recov(error_msg)

            except Exception as e:
                error_msg = f"Item {actual_index}: Error occurred - {e}"
                raise Exception(error_msg)




    except Exception as e:
        print(f"A major error occurred: {e}")
        save_current_index(actual_index)
        return False
    
    finally:
        # Close the browser
        driver.quit()
        print("Browser closed.")
        return True

# Close all chrome processes
def close_all_chrome_processes():
    global driver
    try:
        driver.quit()
        print("Closing all Chrome processes...")
        # Method 1: Using psutil to find and terminate Chrome processes
        for proc in psutil.process_iter(['pid', 'name']):
            if 'chrome' in proc.info['name'].lower():
                try:
                    proc.terminate()
                    proc.wait(timeout=3)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.TimeoutExpired):
                    pass
        
        # Method 2: Using taskkill as backup
        subprocess.run(['taskkill', '/F', '/IM', 'chrome.exe'], 
                     capture_output=True, text=True)
        subprocess.run(['taskkill', '/F', '/IM', 'chromedriver.exe'], 
                     capture_output=True, text=True)
        
        print("All Chrome processes closed.")
    except Exception as e:
        print(f"Error closing Chrome processes: {e}")

# Main program loop - run forever with automatic restart on failure
if __name__ == "__main__":
    while True:
        print("\n" + "="*50)
        print("Starting scraper session")
        print("="*50 + "\n")

        actual_index = 1
        i = 1
        
        try: 
            success = run_scraper()
        except Exception as e:
            error_msg = f"Scraper failed at {actual_index} with error: {e}"
            print(f"Scraper failed at {actual_index} with error: {e}")
            with open(error_log_path, 'a', encoding='utf-8') as error_file:
                error_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {error_msg}\n")
            close_all_chrome_processes()
        
        # If there was an error, wait a bit before restarting
        print("Scraper encountered an error. Restarting in 10 seconds...")

        time.sleep(10)

