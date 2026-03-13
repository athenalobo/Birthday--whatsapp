"""
WhatsApp Birthday Auto-Sender
==============================
Reads birthdays from birthdays.csv and sends a customized WhatsApp
message to specified group(s) on the matching date.

Requirements:
    pip install pywhatkit schedule

Usage:
    1. Fill in birthdays.csv with names and dates.
    2. Set GROUP_NAMES and MESSAGE_TEMPLATE below.
    3. Run: python birthday_whatsapp.py
    4. Keep the script running all day (or schedule it via Task Scheduler).
"""

import csv
import schedule
import time
import pywhatkit as kit
from datetime import datetime
import os

# ──────────────────────────────────────────────
#  CONFIGURATION — edit these!
# ──────────────────────────────────────────────

# List of WhatsApp group names to send messages to.
# These must match EXACTLY how the group appears in WhatsApp Web.
GROUP_NAMES = [
    "Family Group",
    "Friends Group",
]

# Customize the birthday message.
# Use {name} where you want the person's name to appear.
MESSAGE_TEMPLATE = (
    "🎂🎉 Wishing {name} a very Happy Birthday! "
    "May this special day bring you lots of joy and happiness. "
    "Hope you have an amazing year ahead! 🥳🎁"
)

# Path to your CSV file
CSV_FILE = "birthdays.csv"

# Time to send the message (24-hour format)
SEND_HOUR = 9    # 9 AM
SEND_MINUTE = 0  # :00

# How many seconds pywhatkit waits before sending (give WhatsApp Web time to load)
WAIT_TIME = 20

# ──────────────────────────────────────────────
#  CORE LOGIC
# ──────────────────────────────────────────────

def load_birthdays(csv_path):
    """Load birthdays from CSV. Returns list of dicts: {name, month, day}."""
    birthdays = []
    if not os.path.exists(csv_path):
        print(f"[ERROR] CSV file not found: {csv_path}")
        return birthdays

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                name = row["Name"].strip()
                date_str = row["Date"].strip()  # Expected: MM-DD or MM/DD
                date_str = date_str.replace("/", "-")
                month, day = date_str.split("-")
                birthdays.append({
                    "name": name,
                    "month": int(month),
                    "day": int(day),
                })
            except (KeyError, ValueError) as e:
                print(f"[WARNING] Skipping invalid row {row}: {e}")
    return birthdays


def get_todays_birthdays(birthdays):
    """Return list of names whose birthday is today."""
    today = datetime.now()
    return [
        b["name"]
        for b in birthdays
        if b["month"] == today.month and b["day"] == today.day
    ]


def send_birthday_messages():
    """Main function: check for birthdays and send WhatsApp messages."""
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M')}] Checking for birthdays...")

    birthdays = load_birthdays(CSV_FILE)
    todays = get_todays_birthdays(birthdays)

    if not todays:
        print("No birthdays today. Nothing to send.")
        return

    for name in todays:
        message = MESSAGE_TEMPLATE.format(name=name)
        print(f"\n🎂 Birthday found: {name}")
        print(f"   Message: {message}")

        for group in GROUP_NAMES:
            try:
                print(f"   Sending to group: '{group}'...")
                kit.sendwhatmsg_to_group_instantly(
                    group_id=group,
                    message=message,
                    wait_time=WAIT_TIME,
                    tab_close=True,
                    close_time=5,
                )
                print(f"   ✅ Sent to '{group}'")
                time.sleep(10)  # Short pause between groups
            except Exception as e:
                print(f"   ❌ Failed to send to '{group}': {e}")


# ──────────────────────────────────────────────
#  SCHEDULER
# ──────────────────────────────────────────────

def main():
    print("=" * 50)
    print("  WhatsApp Birthday Sender — Running")
    print("=" * 50)
    print(f"  Will check for birthdays daily at {SEND_HOUR:02d}:{SEND_MINUTE:02d}")
    print(f"  Groups: {', '.join(GROUP_NAMES)}")
    print(f"  CSV file: {CSV_FILE}")
    print("=" * 50)

    # Schedule daily check
    schedule_time = f"{SEND_HOUR:02d}:{SEND_MINUTE:02d}"
    schedule.every().day.at(schedule_time).do(send_birthday_messages)

    # Also run once immediately on startup (optional — comment out if unwanted)
    print("\nRunning an immediate check on startup...")
    send_birthday_messages()

    print(f"\nScheduler active. Next run at {schedule_time} each day.")
    print("Keep this window open. Press Ctrl+C to stop.\n")

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()