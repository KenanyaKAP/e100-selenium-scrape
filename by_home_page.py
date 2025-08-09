from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os
import json
import subprocess
import psutil

# Add functions to save and load the current index
def save_current_index(index):
    state_file = os.path.join(os.path.dirname(__file__), "scrape_state.json")
    with open(state_file, 'w') as f:
        json.dump({"last_index": index}, f)
    print(f"Saved current index: {index}")

def load_last_index():
    state_file = os.path.join(os.path.dirname(__file__), "scrape_state.json")
    if os.path.exists(state_file):
        with open(state_file, 'r') as f:
            data = json.load(f)
            last_index = data.get("last_index", 2000)
            restart_index = max(1, last_index - 50)  # Start 50 posts back, but not below 1
            print(f"Loaded last index: {last_index}, restarting from index: {restart_index}")
            return restart_index
    return 2000  # Default starting index if no saved state

# ERROR RECOVERY STRATEGY:
def error_recov():
    global error_msg, i, driver, base_selector, error_log_path
    try:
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
                print(f"Item {i}: Element found after recovery scrolling!")
                
                # Continue with processing this element
                # We need to go back to the main try block logic, but since we can't easily do that,
                # we'll just continue to the next iteration
                break
                
            except NoSuchElementException:
                scroll_attempts += 1
        
        if not found:
            error_msg = f"Item {i}: ELEMENT NOT FOUND after scroll recovery attempt"
            print(error_msg)
            driver.execute_script("window.scrollBy(0, -30000);")
            with open(error_log_path, 'a', encoding='utf-8') as error_file:
                error_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {error_msg}\n")
        
        time.sleep(2)
    except Exception as e:
        error_msg = f"Error during recovery: {e}"
        print(error_msg)

# Main function to initialize browser and run scraping
def run_scraper():
    global driver, base_selector, error_log_path, error_msg, i
    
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

    # Initialize the Chrome driver
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        # Navigate to a website (Google as an example)
        print("Opening Facebook...")
        driver.get("https://www.facebook.com/e100ss/")
        
        # Wait for page to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        
        # Base CSS selector pattern
        base_selector = "body > div:nth-child(7) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(4) > div:nth-child(2) > div:nth-child(1) > div:nth-child(2) > div:nth-child(3) > div:nth-child({}) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1)"
        parent_selector = "body > div:nth-child(7) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(4) > div:nth-child(2) > div:nth-child(1) > div:nth-child(2) > div:nth-child(3)"
        
        # Create output directory if it doesn't exist
        output_dir = os.path.join(os.path.dirname(__file__), "output")
        os.makedirs(output_dir, exist_ok=True)
        
        # Create error log file
        error_log_path = os.path.join(os.path.dirname(__file__), "error.txt")
        
        # Configure starting index - load from saved state if available
        start_index = load_last_index()
        print(f"Fast-forwarding to index {start_index}...")
        


























        
        
        last_index = 1
        max_index_check = 500

        while last_index < start_index:
            
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            driver.execute_script("window.scrollBy(0, 1000000);")
            found_last_index = False
            # decrement loop
            for j in range(last_index + max_index_check, last_index-10, -1):
                try:
                    selector = base_selector.format(j)
                    driver.execute_script("window.scrollBy(0, 1000000);")
                    element = driver.find_element(By.CSS_SELECTOR, selector)
                    found_last_index = True
                    last_index = j
                    break
                except NoSuchElementException:
                    continue

            if found_last_index:
                print(f"Found last index: {last_index}")

                # Delete elements 
                parent_element = driver.find_element(By.CSS_SELECTOR, parent_selector)
                child_count = driver.execute_script("return arguments[0].childElementCount;", parent_element)
                if child_count > 200:
                    for _ in range(child_count - 50):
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
                    print(f"Removed first {child_count - 50} children from parent element.")

                continue
            else:
                print(f"Unable to find elements after checking {max_index_check} indices from {last_index}.")
                error_msg = f"Unable to find elements after checking {max_index_check} indices from {last_index}."
                with open(error_log_path, 'a', encoding='utf-8') as error_file:
                    error_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {error_msg}\n")
                raise Exception(error_msg)
            
            

        # Set the starting index for scraping
        print(f"Last index found: {last_index}")
        print(f"Continue to scrape from index {start_index}...")
        i = last_index








        
        
        
        
        
    















        print(f"Starting to scrape elements from index {i}...")

        # Main scraping loop
        while True:
            try:
                # Save current index periodically
                if i % 20 == 0:
                    save_current_index(i)
                
                # Create the specific selector for this item
                selector = base_selector.format(i)
                
                # Try to find the element
                element = driver.find_element(By.CSS_SELECTOR, selector)
                
                # Scroll to the element
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

                # Click "Lihat selengkapnya" here
                try:
                    # Look for "Lihat selengkapnya" button within the current element
                    see_more_button = element.find_element(By.XPATH, ".//div[contains(text(), 'Lihat selengkapnya') or contains(text(), 'See more')]")
                    driver.execute_script("arguments[0].click();", see_more_button)
                    print(f"Item {i}: Clicked 'Lihat selengkapnya' button")
                except NoSuchElementException:
                    print(f"Item {i}: No 'Lihat selengkapnya' button found")
                
                # Scroll to bottom
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

                # Wait a bit for any dynamic content to load
                time.sleep(1)
                
                # Get the text content
                text_content = element.text.strip()
                
                # Save to file
                filename = f"{i}.txt"
                
                # If banjir, save again to folder. Put your code here
                flood_keywords = ['banjir', 'BANJIR', 'flood', 'FLOOD', 'Banjir', 'Flood', 'genangan', 'kebanjiran', 'terendam']
                is_flood_related = any(keyword.lower() in text_content.lower() for keyword in flood_keywords)
                
                if is_flood_related:
                    # Create flood output directory if it doesn't exist
                    flood_output_dir = os.path.join(os.path.dirname(__file__), "output_banjir")
                    os.makedirs(flood_output_dir, exist_ok=True)
                    
                    # Try to get the post link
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
                    
                    # Save flood-related content with link
                    flood_content = f"POST LINK: {post_link}\n\n{text_content}"
                    flood_filepath = os.path.join(flood_output_dir, filename)
                    
                    with open(flood_filepath, 'w', encoding='utf-8') as f:
                        f.write(flood_content)
                    
                    print(f"Item {i}: FLOOD-RELATED POST saved to output_banjir/{filename}")
                

                # Delete elements 
                parent_element = driver.find_element(By.CSS_SELECTOR, parent_selector)
                child_count = driver.execute_script("return arguments[0].childElementCount;", parent_element)
                if child_count > 200:
                    for _ in range(child_count - 50):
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
                    print(f"Removed first {child_count - 50} children from parent element.")

                
                # print(f"Item {i}: Saved to {filename}")
                i += 1
                
            except NoSuchElementException:
                error_msg = f"Item {i}: ELEMENT NOT FOUND - Attempting recovery..."
                error_recov()
                
            except Exception as e:
                error_msg = f"Item {i}: Error occurred - {e} - Attempting recovery..."
                # error_recov()
                raise Exception(error_msg)

            # Small delay between items
            # time.sleep(0.5)
        
    except Exception as e:
        print(f"A major error occurred: {e}")
        # Save the current index before exiting
        save_current_index(i)
        return False
    
    finally:
        # Close the browser
        driver.quit()
        print("Browser closed.")
        return True

# Close all chrome processes
def close_all_chrome_processes():
    try:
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
        
        try: 
            success = run_scraper()
        except Exception as e:
            print(f"Scraper failed with error: {e}")
            close_all_chrome_processes()
        
        # If there was an error, wait a bit before restarting
        print("Scraper encountered an error. Restarting in 10 seconds...")

        time.sleep(10)

