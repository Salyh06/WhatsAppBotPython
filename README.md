# WhatsApp Bot Python 🤖

A Python-based WhatsApp Web automation bot that sends personalized messages to multiple contacts using Selenium WebDriver. The bot reads contact information from a CSV file and simulates human-like typing to reduce the risk of detection and bans.

---

## ✨ Features

- **Automated Messaging** — Send messages to multiple contacts from a CSV file automatically.
- **Human-Like Typing** — Simulates realistic keystroke delays to avoid spam detection.
- **Persistent Login** — Stores the Chrome browser profile locally (`BotProfile/`) so you only need to scan the QR code once.
- **Anti-Ban Measures** — Random delays between messages (5–12 seconds) and between interactions to mimic human behavior.
- **Error Handling** — Gracefully handles missing contacts, timeouts, and other exceptions without crashing.

---

## 📋 Prerequisites

- **Python 3.8+**
- **Google Chrome** (latest version recommended)
- **ChromeDriver** — Automatically managed by Selenium 4+

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Salyh06/WhatsAppBotPython.git
cd WhatsAppBotPython
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # macOS / Linux
# venv\Scripts\activate    # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the Contact List

Edit `kisiler.csv` with your contacts and messages:

```csv
Name,Message
John,Hello John! How are you?
Jane,Hi Jane, just checking in!
```

> **Note:** The `Name` column should match the contact name **exactly** as it appears in your WhatsApp contacts.

### 5. Run the Bot

```bash
python main.py
```

On the **first run**, a Chrome browser window will open with WhatsApp Web. Scan the QR code with your phone to log in. The session will be saved in the `BotProfile/` directory, so subsequent runs won't require scanning again.

---

## 📁 Project Structure

```
WhatsAppBotPython/
├── main.py              # Main bot script
├── kisiler.csv          # Contact list (Name, Message)
├── requirements.txt     # Python dependencies
├── BotProfile/          # Chrome user profile (auto-generated)
├── .gitignore           # Git ignore rules
├── LICENSE              # GPL-3.0 License
└── README.md            # This file
```

---

## ⚙️ How It Works

1. **Read Contacts** — The bot reads contact names and messages from `kisiler.csv` using Pandas.
2. **Launch Browser** — A Chrome instance opens with a persistent profile for session management.
3. **Open WhatsApp Web** — Navigates to `web.whatsapp.com` and waits for the page to load.
4. **Search & Send** — For each contact:
   - Searches for the contact name in the search bar
   - Selects the first matching result
   - Types the message with randomized keystroke delays
   - Sends the message and waits a random interval before the next one

---

## ⚠️ Disclaimer

> This tool is intended for **educational and personal use only**. Automating WhatsApp may violate [WhatsApp's Terms of Service](https://www.whatsapp.com/legal/terms-of-service). Use it responsibly and at your own risk. The author is not responsible for any account bans or other consequences resulting from the use of this software.

---

## 📄 License

This project is licensed under the **GNU General Public License v3.0** — see the [LICENSE](LICENSE) file for details.
