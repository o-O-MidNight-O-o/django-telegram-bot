# Django Telegram Info Bot

A small **Django Telegram Bot** (built with `python-telegram-bot`) plus a minimal **Django project shell** (admin + sqlite by default).
The bot uses a Telegram keyboard menu (Italia Universities / Migration Tips / About / Contact).

## Features
- `/start` shows a reply-keyboard menu
- Menu buttons reply with predefined info
- Secrets loaded from `.env` via `python-dotenv`

## Tech Stack
- Python 3.10+ (recommended)
- Django 5.x
- python-telegram-bot (async, polling)
- python-dotenv

---
## Project Structure
```txt
.
├─ manage.py
├─ telbot/
│  ├─ settings.py
│  ├─ urls.py
│  ├─ wsgi.py
│  └─ asgi.py
├─ bot/
│  └─ bot.py
├─ requirements.txt
├─ .env.example
├─ .gitignore
└─ README.md

```
> Note: Django is currently only used as a project shell (admin + sqlite).  
> The Telegram bot runs independently via `bot/bot.py`.

---

## Setup (Local)

### 1) Create & activate virtualenv
```bash
python3 -m venv venv
# Linux / macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 2) Install dependencies
```bash
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```
### 3) Configure environment variables
Copy .env.example to .env and fill values

### 4) Run Django (optional)
```bash
python3 manage.py migrate
python3 manage.py runserver
```
Django admin will be at:
http://127.0.0.1:8000/admin/

### Create admin user:
```bash
python manage.py createsuperuser
```
### 5) Run the Telegram Bot
From the same folder where manage.py is:
```bash
python3 bot/bot.py
```
The bot runs in polling mode.

### ✅ Supported Python versions
- Python 3.10 (recommended)
- Python 3.11
- Python 3.12

> 🚫 Do NOT use Python 3.9 or lower, python-telegram-bot >=20 will break, 
Django 5 does not support older versions well