"""
WhatsApp Birthday Auto-Sender (Selenium version)
=================================================
More reliable than pywhatkit — uses Selenium to directly
control WhatsApp Web and actually send the message.

Requirements:
    pip3 install selenium schedule

First-time setup:
    Run once manually so WhatsApp Web can scan the QR code.
    After that, the session is saved and you won't need to scan again.

Usage:
    python3 birthday_whatsapp.py
"""

import csv
import os
import time
import schedule
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ──────────────────────────────────────────────
#  CONFIGURATION — edit these!
# ──────────────────────────────────────────────

# GROUP_NAMES is no longer set here — groups are now per-person in birthdays.csv
# Add a "Groups" column to the CSV with comma-separated group names, e.g.:
#   Mom, 03-12, "HomeMalhar🏠, Family Chat"

MESSAGE_TEMPLATE = (
    "Happy Birthday {name}!🎉🎁Lots of love!"
)

CSV_FILE = "birthdays.csv"

SEND_HOUR = 9
SEND_MINUTE = 0

# Folder to save your WhatsApp login session (so you only scan QR once)
SESSION_DIR = os.path.expanduser("~/whatsapp_session")

# ──────────────────────────────────────────────
#  BROWSER SETUP
# ──────────────────────────────────────────────

def create_driver():
    options = Options()
    # Dedicated profile just for this bot — avoids conflicts with your
    # regular Chrome window being open at the same time.
    profile_path = os.path.expanduser("~/whatsapp_bot_profile")
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_argument("--profile-directory=Default")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-debugging-port=9222")
    # Prevents Chrome from closing immediately on Mac
    options.add_experimental_option("detach", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver

# ──────────────────────────────────────────────
#  WHATSAPP LOGIC
# ──────────────────────────────────────────────

def wait_for_whatsapp_load(driver, timeout=120):
    """Wait until WhatsApp Web is fully loaded. Scan QR if prompted."""
    print("   Scan the QR code in Chrome if prompted, then wait...")
    print("   Waiting up to 2 minutes for WhatsApp Web to load...")
    WebDriverWait(driver, timeout).until(
        lambda d: (
            d.find_elements(By.CSS_SELECTOR, '[data-testid="chat-list"]') or
            d.find_elements(By.CSS_SELECTOR, '#pane-side') or
            d.find_elements(By.CSS_SELECTOR, 'div[aria-label="Chat list"]')
        )
    )
    time.sleep(2)
    print("   WhatsApp Web loaded!")


def debug_dump_html(driver):
    """Print all contenteditable and aria-label elements to help debug selectors."""
    print("\n   🔍 DEBUG: scanning page for interactive elements...")
    els = driver.find_elements(By.CSS_SELECTOR, '[contenteditable="true"]')
    for el in els:
        print(f"      contenteditable: data-tab={el.get_attribute('data-tab')!r} aria-label={el.get_attribute('aria-label')!r} id={el.get_attribute('id')!r}")
    els2 = driver.find_elements(By.CSS_SELECTOR, '[aria-label]')
    seen = set()
    for el in els2:
        lbl = el.get_attribute('aria-label')
        tag = el.tag_name
        key = (tag, lbl)
        if key not in seen and lbl:
            seen.add(key)
            print(f"      aria-label [{tag}]: {lbl!r}")
    print("   🔍 DEBUG END\n")

def find_element_any(driver, selectors, timeout=20):
    """Try multiple CSS selectors, return first match."""
    def _find(d):
        for sel in selectors:
            els = d.find_elements(By.CSS_SELECTOR, sel)
            if els:
                return els[0]
        return None
    return WebDriverWait(driver, timeout).until(_find)

def send_to_group(driver, group_name, message):
    """Find a group by name and send a message to it."""

    # Click the search bar — try multiple known selectors
    try:
        search_box = find_element_any(driver, [
            'input[aria-label="Search or start a new chat"]',
            'input[aria-label="Search or start new chat"]',
            '[data-testid="chat-list-search"]',
            '#side input',
        ])
        search_box.click()
        time.sleep(0.5)
        # Clear any existing text first
        search_box.send_keys(Keys.COMMAND + 'a') if __import__('platform').system() == 'Darwin' else search_box.send_keys(Keys.CONTROL + 'a')
        search_box.send_keys(Keys.DELETE)
        time.sleep(0.3)
        # Use clipboard paste to handle emoji in group names
        import pyperclip, platform
        from selenium.webdriver.common.action_chains import ActionChains
        pyperclip.copy(group_name)
        if platform.system() == "Darwin":
            ActionChains(driver).key_down(Keys.COMMAND).send_keys('v').key_up(Keys.COMMAND).perform()
        else:
            ActionChains(driver).key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
        time.sleep(2.5)
    except Exception as e:
        print(f"   ❌ Could not find search box: {e}")
        return False

    # Find and click the group in results
    try:
        group = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, f'//span[@title="{group_name}"]'))
        )
        group.click()
        time.sleep(2)
    except Exception:
        print(f"   ❌ Could not find group: '{group_name}'")
        print(f"      Make sure the name matches exactly (including emoji).")
        return False

    # Type and send the message
    try:
        message_box = find_element_any(driver, [
            '[data-testid="conversation-compose-box-input"]',
            '[aria-label="Type a message"]',
            '#main div[contenteditable="true"]',
            'div[contenteditable="true"][data-tab="10"]',
        ])
        message_box.click()
        time.sleep(0.5)
        # Use pyperclip to copy message to clipboard, then paste
        # This is the most reliable way to send emoji text via Selenium
        import pyperclip
        pyperclip.copy(message)
        import platform
        if platform.system() == "Darwin":
            from selenium.webdriver.common.action_chains import ActionChains
            ActionChains(driver).key_down(Keys.COMMAND).send_keys('v').key_up(Keys.COMMAND).perform()
        else:
            from selenium.webdriver.common.action_chains import ActionChains
            ActionChains(driver).key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
        time.sleep(0.8)
        message_box.send_keys(Keys.ENTER)
        time.sleep(1.5)
        return True
    except Exception as e:
        print(f"   ❌ Could not type/send message: {e}")
        return False

# ──────────────────────────────────────────────
#  BIRTHDAY LOGIC
# ──────────────────────────────────────────────

def load_birthdays(csv_path):
    birthdays = []
    if not os.path.exists(csv_path):
        print(f"[ERROR] CSV file not found: {csv_path}")
        return birthdays
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                name = row["Name"].strip()
                date_str = row["Date"].strip().replace("/", "-")
                month, day = date_str.split("-")
                # Read groups from CSV, fallback to empty list if column missing
                raw_groups = row.get("Groups", "").strip()
                groups = [g.strip() for g in raw_groups.split(",") if g.strip()] if raw_groups else []
                birthdays.append({"name": name, "month": int(month), "day": int(day), "groups": groups})
            except (KeyError, ValueError) as e:
                print(f"[WARNING] Skipping invalid row {row}: {e}")
    return birthdays

def get_todays_birthdays(birthdays):
    today = datetime.now()
    return [b for b in birthdays if b["month"] == today.month and b["day"] == today.day]

# ──────────────────────────────────────────────
#  MAIN SEND JOB
# ──────────────────────────────────────────────

def send_birthday_messages():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M')}] Checking for birthdays...")

    birthdays = load_birthdays(CSV_FILE)
    todays = get_todays_birthdays(birthdays)

    if not todays:
        print("No birthdays today. Nothing to send.")
        return

    names = [b["name"] for b in todays]
    print(f"🎂 Found {len(todays)} birthday(s) today: {', '.join(names)}")

    driver = create_driver()
    try:
        driver.get("https://web.whatsapp.com")
        wait_for_whatsapp_load(driver)

        for person in todays:
            name = person["name"]
            groups = person["groups"]
            message = MESSAGE_TEMPLATE.format(name=name)
            print(f"\n   Sending for: {name}")
            print(f"   Message: {message}")

            if not groups:
                print(f"   ⚠️  No groups listed for {name} in CSV — skipping.")
                continue

            for group in groups:
                print(f"   → Group: '{group}'")
                success = send_to_group(driver, group, message)
                if success:
                    print(f"   ✅ Sent!")
                time.sleep(3)

    finally:
        time.sleep(2)
        driver.quit()

# ──────────────────────────────────────────────
#  SCHEDULER
# ──────────────────────────────────────────────

def main():
    print("=" * 50)
    print("  WhatsApp Birthday Sender — Running")
    print("=" * 50)
    print(f"  Daily send time: {SEND_HOUR:02d}:{SEND_MINUTE:02d}")
    print(f"  Groups: defined per-person in {CSV_FILE}")
    print(f"  CSV: {CSV_FILE}")
    print(f"  Session saved at: {SESSION_DIR}")
    print("=" * 50)

    schedule_time = f"{SEND_HOUR:02d}:{SEND_MINUTE:02d}"
    schedule.every().day.at(schedule_time).do(send_birthday_messages)

    print("\nRunning an immediate check on startup...")
    send_birthday_messages()

    print(f"\nScheduler active. Next run at {schedule_time} each day.")
    print("Keep this window open. Press Ctrl+C to stop.\n")

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()