import undetected_chromedriver as uc
import time
from selenium.webdriver.common.by import By
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def read_text_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        # Strip newline characters and any surrounding whitespace
        lines = [line.strip() for line in lines if line.strip()]
        return "".join(lines)

def scrape_upwork_data(search_query, num_jobs):
    import os
    # Create a local folder for the automation profile to avoid conflicts
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(current_dir)
    user_data_dir = os.path.join(project_dir, 'automation_chrome_profile')
    
    if not os.path.exists(user_data_dir):
        os.makedirs(user_data_dir)

    print(Fore.CYAN + "Launching Stealth Browser (Isolated Profile)...")
    
    options = uc.ChromeOptions()
    options.add_argument(f'--user-data-dir={user_data_dir}')
    options.add_argument('--start-maximized')
    options.add_argument('--disable-notifications')
    
    print(Fore.CYAN + "Connecting to Chrome service...")
    
    try:
        # Initializing without the 'Default' forced sub-profile to make it cleaner
        driver = uc.Chrome(options=options, use_subprocess=True)
    except Exception as e:
        print(Fore.RED + f"\n[ERROR] Could not open Chrome: {e}")
        return []

    print(Fore.GREEN + "[OK] Browser launched!")
    job_listings = []

    try:
        # Check if we are already logged in to Upwork
        driver.get('https://www.upwork.com/ab/account-security/login')
        time.sleep(5)
        
        if "login" in driver.current_url.lower():
            print(Fore.YELLOW + "Attempting Automated Login...")
            
            import os
            from dotenv import load_dotenv
            
            # Debug: Check if .env exists
            env_path = os.path.join(os.getcwd(), '.env')
            print(Fore.CYAN + f"Looking for .env at: {env_path}")
            if os.path.exists(env_path):
                print(Fore.GREEN + "[OK] .env file found.")
            else:
                print(Fore.RED + "[ERROR] .env file NOT found in current directory.")
            
            load_dotenv(env_path, override=True)
            
            username = os.getenv("UPWORK_USERNAME")
            password = os.getenv("UPWORK_PASSWORD")
            
            if not username or not password:
                print(Fore.RED + f"[ERROR] UPWORK_USERNAME or UPWORK_PASSWORD not found in .env. Current env Keys: {list(os.environ.keys())}")
                print(Fore.YELLOW + "Please add them to your .env file to use automated login.")
                input(Fore.WHITE + "Press ENTER after you have manually logged in...")
            else:
                try:
                    from selenium.webdriver.support.ui import WebDriverWait
                    from selenium.webdriver.support import expected_conditions as EC
                    
                    print(Fore.CYAN + f"Step 1: Entering username ({username})...")
                    
                    # Wait for Username Field
                    wait = WebDriverWait(driver, 20)
                    user_input = wait.until(EC.presence_of_element_located((By.ID, 'login_username')))
                    
                    # Clear and type username
                    user_input.clear()
                    for char in username:
                        user_input.send_keys(char)
                        time.sleep(0.1)
                    
                    time.sleep(1)
                    print(Fore.CYAN + "Step 2: Clicking Continue...")
                    continue_btn = wait.until(EC.element_to_be_clickable((By.ID, 'login_password_continue')))
                    driver.execute_script("arguments[0].click();", continue_btn)
                    
                    # Wait for password field to appear
                    print(Fore.CYAN + "Step 3: Waiting for password field...")
                    pass_input = wait.until(EC.visibility_of_element_located((By.ID, 'login_password')))
                    time.sleep(2) # Extra buffer for transition
                    
                    print(Fore.CYAN + "Step 4: Entering password...")
                    pass_input.clear()
                    try:
                        for char in password:
                            pass_input.send_keys(char)
                            time.sleep(0.1)
                    except:
                        # Fallback to JS if send_keys is blocked
                        driver.execute_script(f"arguments[0].value = '{password}';", pass_input)
                        
                    time.sleep(1)
                    print(Fore.CYAN + "Step 5: Clicking Login button...")
                    login_btn = wait.until(EC.element_to_be_clickable((By.ID, 'login_control_continue')))
                    driver.execute_script("arguments[0].click();", login_btn)
                    
                    print(Fore.GREEN + "[OK] Login submitted! Checking for redirects or 2FA...")
                    time.sleep(10)
                    
                    if "login" in driver.current_url.lower():
                        print(Fore.YELLOW + "[WARN] Still on login page. You might need to solve a Captcha or entering 2FA code manually.")
                        input(Fore.WHITE + "Please finish the login manually in Chrome, then press ENTER here...")
                except Exception as e:
                    print(Fore.RED + f"[ERROR] Automated login encountered a snag: {e}")
                    print(Fore.YELLOW + "This usually means Upwork changed its page or is showing a Captcha.")
                    print(Fore.YELLOW + "PLEASE FINISH LOGGING IN MANUALLY IN THE CHROME WINDOW.")
                    input(Fore.WHITE + "Press ENTER here only AFTER you see your Upwork Feed/Dashboard...")

        # Now proceed to search
        url = f'https://www.upwork.com/nx/search/jobs?q={search_query}&sort=recency&page=1&per_page={num_jobs}'
        print(Fore.CYAN + f"Opening Upwork Search: {search_query}")
        driver.get(url)

        # Initial wait
        time.sleep(5)

        # Loop to handle Captcha and wait for content
        max_retries = 3
        for attempt in range(max_retries):
            # Check for Cloudflare / Verification
            if "Just a moment..." in driver.title or "Verify you are human" in driver.page_source or not driver.find_elements(By.CSS_SELECTOR, 'article[data-test="JobTile"]'):
                
                if "Just a moment..." in driver.title or "Verify you are human" in driver.page_source:
                    print(Fore.RED + f"\n[Attempt {attempt+1}] Cloudflare/Verification wall detected!")
                    print(Fore.YELLOW + "Action Required: Please check the Chrome window and solve the captcha.")
                else:
                    print(Fore.YELLOW + f"\n[Attempt {attempt+1}] No job tiles found yet. Page might still be loading or blocked.")
                
                print(Fore.GREEN + "TIP: If you see a login screen, logging in will help bypass these checks permanently.")
                input(Fore.WHITE + "Press ENTER here only AFTER you see the actual list of jobs in Chrome...")
                
                print(Fore.CYAN + "Refresing and waiting for content to settle...")
                time.sleep(5)
            
            # Try to find jobs again
            jobs = driver.find_elements(By.CSS_SELECTOR, 'article[data-test="JobTile"]')
            if jobs:
                print(Fore.GREEN + "[OK] Successfully detected " + str(len(jobs)) + " job tiles!")
                break
            else:
                if attempt < max_retries - 1:
                    print(Fore.YELLOW + "Still no jobs found. Let's try one more time...")
                else:
                    print(Fore.RED + "[FAILED] Failed to find jobs after multiple attempts.")

        # Extract and collect job details
        for job in jobs:
            try:
                # Use find_elements to check existence before access to avoid crashes
                title_elements = job.find_elements(By.CSS_SELECTOR, 'h2.job-tile-title > a')
                if not title_elements: continue
                
                title = title_elements[0].text.strip()
                link = title_elements[0].get_attribute('href')
                
                print(Fore.BLUE + f"Found Job: {title[:50]}...")
                
                # Robust description extraction
                description = "N/A"
                desc_selectors = [
                    'div[data-test="JobTileDetails"] > div > div > p',
                    'span[data-test="job-description-text"]',
                    '.up-line-clamp-v2'
                ]
                for sel in desc_selectors:
                    found = job.find_elements(By.CSS_SELECTOR, sel)
                    if found:
                        description = found[0].text.strip()
                        break
                
                job_info = job.find_element(By.CSS_SELECTOR, 'ul.job-tile-info-list')
                job_type = ""
                try:
                    job_type = job_info.find_element(By.CSS_SELECTOR, 'li[data-test="job-type-label"]').text.strip()
                except: pass
                
                experience_level = ""
                try:
                    experience_level = job_info.find_element(By.CSS_SELECTOR, 'li[data-test="experience-level"]').text.strip()
                except: pass

                # Check for budget (fixed price or hourly)
                budget = "N/A"
                try:
                    budget = job_info.find_element(By.CSS_SELECTOR, 'li[data-test="is-fixed-price"]').text.strip()
                except:
                    try:
                        budget = job_info.find_element(By.CSS_SELECTOR, 'li[data-test="duration-label"]').text.strip()
                    except: pass

                job_listings.append({
                    'title': title,
                    'link': link,
                    'description': description,
                    'job_type': job_type,
                    'experience_level': experience_level,
                    'budget': budget
                })
            except Exception as e:
                # print(f'Error parsing job listing: {e}')
                continue

    finally:
        # Close the browser
        driver.quit()

    return job_listings

def save_jobs_to_file(job_listings, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        for job in job_listings:
            file.write(f"Title: {job['title']}\n")
            file.write(f"Link: {job['link']}\n")
            file.write(f"Description: {job['description']}\n")
            file.write(f"Job Type: {job['job_type']}\n")
            file.write(f"Experience Level: {job['experience_level']}\n")
            file.write(f"Budget: {job['budget']}\n")
            file.write("\n---\n\n")