# Meta Telegram Integration

Minimal Telegram integration based on `Telethon`.

## Files

- `telegram_bridge.py` - CLI for login, dialogs, and message reading
- `requirements.txt` - Python dependency list
- `.env.example` - required environment variables example

## Setup

1. Create and activate a Python environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in:

- `TELEGRAM_API_ID`
- `TELEGRAM_API_HASH`
- `TELEGRAM_PHONE`

4. Log in:

```bash
python3 telegram_bridge.py login
```

## Usage

List dialogs:

```bash
python3 telegram_bridge.py dialogs --limit 20
```

Read messages:

```bash
python3 telegram_bridge.py messages "username_or_chat_name" --limit 20
```

## Notes

- `.env` and `telegram_user.session` are intentionally excluded from git.
- The Telegram session remains local and is not committed to GitHub.
