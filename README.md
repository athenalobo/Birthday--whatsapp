# 🎂 WhatsApp Birthday Bot

> Automatically sends personalised birthday messages to your WhatsApp groups — every morning, on the right day, without you having to remember anything.

---

## 📋 What You'll Need

Before starting, make sure you have:
- A **MacBook** (this guide is written for Mac)
- An **iPhone** with WhatsApp installed
- A **Google Chrome** browser ([download here](https://www.google.com/chrome) if you don't have it)
- An internet connection

That's it. Everything else is installed as part of this guide.

---

## 🚀 Step 1 — Download the Bot

You're going to **clone** (download) this project from GitHub to your Mac.

### 1a. Open Terminal

Press **Command + Space**, type **Terminal**, and press **Enter**. A black-and-white window will open — that's Terminal. Don't worry, you'll only type a few things in it.

### 1b. Install Git (if needed)

Type this and press Enter:

```
git --version
```

- If you see something like `git version 2.x.x` → you're good, move on.
- If a pop-up appears asking you to install Developer Tools → click **Install** and wait for it to finish, then try again.

### 1c. Clone the project

In Terminal, type this exactly (copy-paste works fine) and press Enter:

```
git clone https://github.com/athenalobo/Birthday--whatsapp.git
```

Then navigate into the folder:

```
cd whatsapp-birthday-bot
```

You've now downloaded everything. ✅

---

## 🐍 Step 2 — Install Python

Python is the programming language the bot runs on.

### Check if you already have it

In Terminal, type:

```
python3 --version
```

- If you see `Python 3.x.x` → you already have it! Skip to Step 3.
- If you get an error → follow the steps below.

### Install Python

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Click the big yellow **Download Python** button
3. Open the downloaded file and follow the installer (just keep clicking Continue → Install)
4. Once done, **close Terminal and reopen it**, then check again with `python3 --version`

---

## 📦 Step 3 — Install the Required Packages

The bot needs three small tools. In Terminal, type this and press Enter:

```
pip3 install selenium schedule pyperclip
```

You'll see a lot of text scrolling — that's normal. Wait for it to finish (about 30 seconds).

> 💡 If you get a permissions error, try:
> ```
> pip3 install --user selenium schedule pyperclip
> ```

---

## 🎂 Step 4 — Add Your Birthdays

Open the **birthdays.csv** file in your project folder:

1. Open **Finder**
2. In the sidebar, click your home folder (the one with a house icon, named after you)
3. Open the **whatsapp-birthday-bot** folder
4. Double-click **birthdays.csv** — it should open in Numbers (Apple's spreadsheet app)

The file has **3 columns**:

| Column | What to put | Example |
|--------|-------------|---------|
| **Name** | The person's name, as you want it in the message | `Mom` |
| **Date** | Their birthday in MM-DD format (month first, then day) | `03-12` for March 12th |
| **Groups** | The WhatsApp group name(s) to send the message t, the name needs to be exaclty matching, inclusing emojis | `HomeMalhar🏠` |. 

### Filled-in example

| Name | Date | Groups |
|------|------|--------|
| Mom | 03-12 | HomeMalhar🏠 |
| Dad | 06-15 | HomeMalhar🏠, Me: Recipes4Malhar |
| Careena | 11-22 | Sisters❣️ |

To send to **multiple groups**, separate them with a comma in the Groups column.

### ⚠️ Group names must match exactly

The group name must be **exactly** as it appears in WhatsApp — same spelling, capitalisation, and emoji. Even one extra space will cause it to not find the group.

**How to find the exact group name on your iPhone:**
1. Open WhatsApp
2. Tap on the group chat
3. Tap the group name at the very top of the chat screen
4. The full name is shown at the top — copy it exactly into your CSV

### Save the file after editing

1. In Numbers, click **File → Export To → CSV**
2. Save it back to the same **whatsapp-birthday-bot** folder with the same name: `birthdays.csv`
3. If it asks about the format, click **Keep**

---

## ✏️ Step 5 — Customise Your Birthday Message

1. In Finder, open the **whatsapp-birthday-bot** folder
2. Right-click the file **birthday_whatsapp.py** → **Open With → TextEdit**
3. Find this section near the top:

```
MESSAGE_TEMPLATE = (
    "Happy Birthday {name}!🎉🎁Lots of love!"
)
```

4. Change the message to whatever you like. Keep `{name}` wherever you want the person's name — the bot fills it in automatically.

**Example:**
```
MESSAGE_TEMPLATE = (
    "🎂 Wishing {name} a very Happy Birthday! Hope your day is filled with love and joy! ❤️"
)
```

5. Save the file: **Command + S**

---

## ▶️ Step 6 — Run the Bot

### Open Terminal and go to the project folder

1. Press **Command + Space**, type **Terminal**, press **Enter**
2. Type `cd ` (the letters c, d, and a space)
3. Open **Finder**, find the **whatsapp-birthday-bot** folder, and **drag it into the Terminal window** — the path fills in automatically
4. Press **Enter**

### Start the bot

Type this and press Enter:

```
python3 birthday_whatsapp.py
```

> 💡 If you see an error like `command not found`, try this instead:
> ```
> /opt/miniconda3/bin/python3 birthday_whatsapp.py
> ```

---

## 📱 Step 7 — Scan the QR Code (First Time Only)

When the bot starts, a Chrome window opens with WhatsApp Web. The first time, it shows a **QR code** that you scan with your iPhone:

1. On your **iPhone**, open **WhatsApp**
2. Tap **Settings** (bottom right corner)
3. Tap **Linked Devices**
4. Tap **Link a Device**
5. Hold your iPhone camera up to the QR code on your screen

WhatsApp Web loads your chats within a few seconds. **You only do this once** — after that, the login is saved and the bot goes straight to sending.

---

## 💤 Step 8 — Let It Run

The bot checks for birthdays every day at **9:00 AM** and sends messages automatically.

**To keep it working:**
- ✅ Leave the Terminal window open (you can minimise it — just don't close it)
- ✅ Keep your MacBook on and connected to Wi-Fi on the day of birthdays
- ✅ Make sure Chrome stays installed

**To stop the bot:** click the Terminal window and press **Control + C**

**To start it again:** repeat Step 6 (just the "Start the bot" part — you don't need to reinstall anything)

---

## ✏️ Adding or Changing Birthdays Later

Any time you want to update your birthday list:

1. Open **birthdays.csv** in Numbers (Step 4)
2. Make your changes
3. Export back as CSV: **File → Export To → CSV** → save with the same name in the same folder
4. Stop the bot (Control + C) and start it again (Step 6)

---

## 🐛 Something Not Working?

| Problem | What to do |
|---------|------------|
| `No module named 'schedule'` | Run: `pip3 install selenium schedule pyperclip` |
| Chrome window closes immediately | Close all Chrome windows first, then run the bot again |
| "Could not find group: XYZ" | The group name in your CSV doesn't match WhatsApp exactly — check spelling, spaces, and emoji |
| QR code appears every time | Just scan it again — it takes 5 seconds |
| Says ✅ Sent but no message appeared | Close Chrome fully, wait 10 seconds, and run the bot again |
| `python3: command not found` | Reinstall Python (Step 2) and restart Terminal after |

---

## 📁 What's in This Folder

```
whatsapp-birthday-bot/
├── birthday_whatsapp.py   ← the bot itself (no need to touch this)
├── birthdays.csv          ← YOUR list of birthdays (edit this!)
└── README.md              ← this guide
```

---

*Made with ❤️ — set it up once and never miss a birthday again 🎂*