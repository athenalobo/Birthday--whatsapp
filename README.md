# 🎂 WhatsApp Birthday Bot

> *Because forgetting a birthday is not an option — but remembering one shouldn't require effort either.*

Never send a late birthday message again. This little Python script wakes up every morning, checks if anyone on your list is celebrating today, and fires off a personalized WhatsApp message to your group(s) — all while you're still asleep.

```
🎉 Happy Birthday, Grandma Fatima! 🎉
   → sent to "Family Group" at 9:00 AM ✅
   → sent to "Friends Circle" at 9:00 AM ✅
```

---

## ✨ Features

- 📅 Reads birthdays from a simple CSV file 
- 💬 Fully customizable message template with the birthday person's name
- 👥 Sends to one or multiple WhatsApp groups simultaneously
- ⏰ Runs on a daily schedule
- 🪶 Lightweight: just Python + two packages

---

## 🚀 Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/whatsapp-birthday-bot.git
cd whatsapp-birthday-bot
```

### 2. Install dependencies

```bash
pip3 install pywhatkit schedule
```

### 3. Add your birthdays

Edit `birthdays.csv`:

| Name         | Date  |
|--------------|-------|
| Sarah        | 03-15 |
| Uncle Karim  | 12-30 |
| Grandma      | 07-04 |

Date format: `MM-DD` — no year needed (it's their birthday every year 🙃)

### 4. Configure the script

Open `birthday_whatsapp.py` and edit the config section at the top:

```python
GROUP_NAMES = ["Family Group", "Friends Circle"]  # exact WhatsApp group names

MESSAGE_TEMPLATE = (
    "🎂🎉 Wishing {name} a very Happy Birthday! "
    "May this year bring you all the joy. 🥳"
)

SEND_HOUR = 9    # sends at 9:00 AM
SEND_MINUTE = 0
```

### 5. Run it

```bash
python3 birthday_whatsapp.py
```

Chrome will open WhatsApp Web, find the group, and send the message automatically. Keep the terminal window open for the scheduler to keep running.

---

## ⚙️ Auto-run on Mac (optional)

Want it to run every morning without thinking about it? Use `cron`:

```bash
crontab -e
```

Add this line:

```
55 8 * * * /usr/bin/python3 /Users/YourName/birthday_whatsapp.py >> /Users/YourName/birthday_log.txt 2>&1
```

Replace `/Users/YourName/` with your actual path. Now it'll wake up at 8:55 AM every day on its own. ☕

---

## 🔧 How it works

```
Every day at 9 AM
       │
       ▼
  Read birthdays.csv
       │
       ▼
  Is today anyone's birthday? ──── No ──▶ Go back to sleep 😴
       │
      Yes
       ▼
  Build personalized message
       │
       ▼
  Open WhatsApp Web in Chrome
       │
       ▼
  Send to each group 🎉
```

It uses [pywhatkit](https://github.com/Ankit404butfound/PyWhatKit) under the hood, which automates WhatsApp Web via Chrome. Your computer needs to be on and WhatsApp Web needs to be logged in.

---

## 🐛 Troubleshooting

| Problem | Fix |
|---|---|
| "Group not found" | Group name in `GROUP_NAMES` must match WhatsApp **exactly** (case-sensitive) |
| Chrome doesn't open | Make sure Chrome is installed and you've logged into WhatsApp Web before |
| Message sends too fast | Increase `WAIT_TIME` from `20` to `30` in the script |
| Script stops running | Keep the terminal open, or set up the cron job above |

---

## 📁 Project structure

```
whatsapp-birthday-bot/
├── birthday_whatsapp.py   # main script
├── birthdays.csv          # your birthday list
└── README.md              # you are here
```

---

## 🤝 Contributing

Found a bug? Want to add support for Windows, Telegram, or emoji-only messages? PRs are welcome!

---

## 📜 License

MIT — do whatever you want with it. Just don't forget *your* mom's birthday. 🎂