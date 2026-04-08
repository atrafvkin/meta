куда вставить данные

файл:
/Users/travkin/Documents/meta/.env

вставь сюда:

TELEGRAM_API_ID=твой app api id
TELEGRAM_API_HASH=твой app api hash
TELEGRAM_PHONE=твой номер в формате +7...

пример:

TELEGRAM_API_ID=12345678
TELEGRAM_API_HASH=0123456789abcdef0123456789abcdef
TELEGRAM_PHONE=+79990000000

после заполнения выполни:

cd /Users/travkin/Documents/meta
python3 telegram_bridge.py login

если вход успешный, появится строка:
logged in as: ...

после этого можно смотреть чаты:

python3 telegram_bridge.py dialogs --limit 20

и сообщения:

python3 telegram_bridge.py messages "username_или_название_чата" --limit 20
