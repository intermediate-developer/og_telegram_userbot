# OG Telegram Userbot
Instructions on how to run the bot.
A modular Telegram userbot built with Python and Telethon, with utility, fun, quiz, roast, information and AI features.

## Features

- Modular command system
- Automatic module loading
- Ping & network tools
- Joke system
- Roast system
- Truth & Dare
- Quiz with score tracking and leaderboard
- Calculator
- Telegram user information
- AI assistant
- Fun/bonus commands
- Welcome messages
- Owner-only controls
- Local JSON data storage
- Chart generation

## Commands

> **Default prefix:** `$`

### Network

| Command | Usage | Description |
|---|---|---|
| `$ping` | `$ping` | Shows Telegram response/ping time |
| `$pingtest` | `$pingtest` | Runs a short ping test |
| `$net` | `$net` | Tests network speed |
| `$uptime` | `$uptime` | Shows system/bot uptime information |

### Jokes

| Command | Usage | Description |
|---|---|---|
| `$joke` | `$joke` | Sends a random joke |
| `$joke <category>` | `$joke <category>` | Sends a joke from a selected category |

### Roast

| Command | Usage | Description |
|---|---|---|
| `$roast` | Reply to a user + `$roast` | Starts roasting the replied user |
| `$roast <username>` | `$roast @username` | Starts roasting a username |
| `$unroast` | Reply to a roasted user + `$unroast` | Stops the active roast |
| `$unroast <username>` | `$unroast @username` | Stops roasting that user |

### Truth & Dare

| Command | Usage | Description |
|---|---|---|
| `$truth boys` | `$truth boys` | Gets a truth question for boys |
| `$truth girls` | `$truth girls` | Gets a truth question for girls |
| `$dare boys` | `$dare boys` | Gets a dare for boys |
| `$dare girls` | `$dare girls` | Gets a dare for girls |

### Quiz

| Command | Usage | Description |
|---|---|---|
| `$quiz` | `$quiz` | Starts the quiz registration |
| `$myquizscores` | `$myquizscores` | Shows your quiz statistics |
| `$quizleaderboard` | `$quizleaderboard` | Shows the quiz leaderboard |
| `$resetleaderboard` | `$resetleaderboard` | Resets the leaderboard — owner only |

During registration, the quiz asks for:

```text
$quiz
Name Surname Age
```

The quiz uses multiple question sets, timed answers, score tracking and persistent JSON data.

### User Information

| Command | Usage | Description |
|---|---|---|
| `$whois` | Reply to a user + `$whois` | Shows detailed information about the replied user |
| `$whois @username` | `$whois @username` | Shows information about a username |

### AI

| Command | Usage | Description |
|---|---|---|
| `$aiask <question>` | `$aiask your question` | Sends a question to the AI module |

### Other Modules

The project also contains:

```text
bonus.py
calculator.py
fun.py
fun2.py
fun3.py
welcome.py
```

These modules provide additional bot functionality and are loaded automatically from the `modules/` directory.

## Project Structure

```text
OG_TELEGRAM_USERBOT/
│
├── bot.py
├── config_sample.py
├── permission.py
├── string_session.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── aiask.py
│   ├── bonus.py
│   ├── calculator.py
│   ├── fun.py
│   ├── fun2.py
│   ├── fun3.py
│   ├── joke.py
│   ├── ping.py
│   ├── quiz.py
│   ├── roast.py
│   ├── truthdare.py
│   ├── userinfo.py
│   └── welcome.py
│
├── graphs/
├── temp_charts/
├── quiz_data.json
├── roasts.json
├── roast_data.txt
├── username_history.json
├── message_frequency.json
└── full_calculator_graphs.pdf
```

## Installation

### 1. Clone

```bash
git clone <YOUR_REPOSITORY_URL>
cd OG_TELEGRAM_USERBOT
```

### 2. Create virtual environment

Windows:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install requirements

```bash
pip install -r requirements.txt
```

## Configuration

Use `config_sample.py` as the configuration template.

Required Telegram credentials:

```python
API_ID = "YOUR_API_ID"
API_HASH = "YOUR_API_HASH"
STRING_SESSION = "YOUR_STRING_SESSION"
PREFIX = "$"
```

If the AI module is enabled:

```python
OPENAI_API_KEY = "YOUR_API_KEY"
```

Do **not** commit real credentials or session strings to GitHub.

## String Session

Generate a Telethon string session with:

```bash
python string_session.py
```

A string session is sensitive authentication data.

**Never share or upload it publicly.**

## Run

```bash
python bot.py
```

The main program connects to Telegram and automatically loads the Python modules from `modules/`.

## Requirements

The project uses the packages listed in `requirements.txt`, including:

- Pyrogram
- pytz
- TgCrypto
- yt-dlp
- PyTgCalls
- speedtest-cli
- psutil

## Security

Before publishing to GitHub, make sure the repository does **not** contain:

```text
.env
*.session
*.session-journal
venv/
.venv/
__pycache__/
*.pyc
```

Also make sure real:

- Telegram API ID
- Telegram API Hash
- String Session
- AI/API keys

are not committed to the repository.

## Disclaimer

This project is provided for educational and personal-use purposes.

Use it responsibly and comply with Telegram's Terms of Service and applicable laws and policies. The author is not responsible for account restrictions, misuse of the software, or actions performed using the userbot.

## Author

**Ishan**

If you find the project useful, consider giving the repository a ⭐.
