import argparse
import asyncio
import os
from pathlib import Path

from telethon import TelegramClient
from telethon.network.connection.tcpabridged import ConnectionTcpAbridged


BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"
SESSION_PATH = BASE_DIR / "telegram_user"


def load_env_file(path: Path) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        os.environ.setdefault(key, value)


def require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise SystemExit(f"missing required env var: {name}")
    return value


async def cmd_login(client: TelegramClient) -> None:
    await client.start(phone=require_env("TELEGRAM_PHONE"))
    me = await client.get_me()
    print(f"logged in as: {me.first_name} ({me.id})")


async def cmd_dialogs(client: TelegramClient, limit: int) -> None:
    async for dialog in client.iter_dialogs(limit=limit):
        print(f"{dialog.id}\t{dialog.name}")


async def cmd_messages(client: TelegramClient, target: str, limit: int) -> None:
    entity = await client.get_entity(target)
    async for message in client.iter_messages(entity, limit=limit):
        sender_id = getattr(message, "sender_id", None)
        text = (message.text or "").replace("\n", "\\n")
        print(f"{message.id}\t{sender_id}\t{text}")


async def main() -> None:
    load_env_file(ENV_PATH)

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("login")

    dialogs_parser = subparsers.add_parser("dialogs")
    dialogs_parser.add_argument("--limit", type=int, default=20)

    messages_parser = subparsers.add_parser("messages")
    messages_parser.add_argument("target")
    messages_parser.add_argument("--limit", type=int, default=20)

    args = parser.parse_args()

    api_id = int(require_env("TELEGRAM_API_ID"))
    api_hash = require_env("TELEGRAM_API_HASH")

    client = TelegramClient(
        str(SESSION_PATH),
        api_id,
        api_hash,
        use_ipv6=False,
        connection=ConnectionTcpAbridged,
    )
    await client.connect()

    try:
        if args.command == "login":
            await cmd_login(client)
        elif args.command == "dialogs":
            await cmd_dialogs(client, args.limit)
        elif args.command == "messages":
            await cmd_messages(client, args.target, args.limit)
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
