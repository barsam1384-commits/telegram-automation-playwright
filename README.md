# Telegram Automation with Playwright

A Python automation project that uses **Playwright** to interact with **Telegram Web**.

This project reads contacts and messages from Excel files, automatically creates Telegram contacts, and sends messages through Telegram Web using a persistent browser session.

---

## Features

* Read contacts from Excel (`contacts.xlsx`)
* Read messages from Excel (`message.xlsx`)
* Automatically create Telegram contacts
* Send messages through Telegram Web
* Persistent login session (no need to scan QR code every run)
* Built with Playwright Sync API
* Modular project structure

---

## Project Structure

```text
telegram-automation-playwright/
│
├── main.py
├── telegram_bot.py
├── excel_reader.py
├── contacts.xlsx
├── message.xlsx
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Technologies Used

* Python
* Playwright
* OpenPyXL
* Telegram Web

---

## Installation

Clone the repository:

```bash
git clone https://github.com/barsam1384-commits/telegram-automation-playwright.git
```

Go to the project folder:

```bash
cd telegram-automation-playwright
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

---

## Usage

1. Log into Telegram Web.
2. Keep the persistent session folder.
3. Add contacts to `contacts.xlsx`.
4. Add messages to `message.xlsx`.
5. Run:

```bash
python main.py
```

---

## Screenshots

You can add screenshots of:

* Telegram Web
* Contact creation
* Message sending
* Terminal output

Example:

```
README_images/
    telegram_home.png
    sending_message.png
```

---

## Future Improvements

* Send photos and videos
* Random delay between messages
* Better error handling
* Progress bar
* GUI using PySide6
* Logging system

---

## Disclaimer

This project is intended for educational purposes only.

Users are responsible for complying with Telegram's Terms of Service and avoiding spam or abusive automation.

---

## Author

**Barsam Mikaealzadeh**

GitHub:
https://github.com/barsam1384-commits
