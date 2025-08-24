# test_bot.py
import os, asyncio, re, requests
from dotenv import load_dotenv, find_dotenv
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.exceptions import TelegramUnauthorizedError

# ЯВНО: сначала .env, затем .env.local (override=True)
env = find_dotenv(".env", usecwd=True);      load_dotenv(env, override=False)
envl = find_dotenv(".env.local", usecwd=True); load_dotenv(envl, override=True)

TOKEN = (os.getenv("BOT_TOKEN") or "").strip()
CHAT_ID = int(os.getenv("TELEGRAM_TARGET_CHAT_ID") or "0")

# Печать с маскировкой и проверками
def sanitize(s: str) -> str:
    return s[:8] + "..." + s[-6:] if s else ""
print("Using .env     :", env or "—")
print("Using .env.local:", envl or "—")
print("BOT_TOKEN mask :", sanitize(TOKEN))
print("CHAT_ID        :", CHAT_ID)

# Нет ли кавычек/невидимых символов?
print("Has quotes?    :", any(c in TOKEN for c in "\"' "))
print("Non-ASCII?     :", any(ord(c) > 127 for c in TOKEN))
print("Regex match?   :", bool(re.match(r"^\d{6,12}:[A-Za-z0-9_\-]{20,}$", TOKEN)))

# Прямая проверка через HTTPS (обходит aiogram)
r = requests.get(f"https://api.telegram.org/bot{TOKEN}/getMe", timeout=15)
print("GET getMe HTTP :", r.status_code, r.text[:200])

async def main():
    if not TOKEN: raise RuntimeError("BOT_TOKEN пустой")
    bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    try:
        me = await bot.get_me()
        print("✅ getMe OK:", me.username)
        if CHAT_ID == 0: raise RuntimeError("TELEGRAM_TARGET_CHAT_ID пустой")
        await bot.send_message(CHAT_ID, "✅ Тестовое сasdasdsообщение")
        print("✅ send_message OK")
    except TelegramUnauthorizedError:
        print("❌ Unauthorized: токен не принят Telegram (неверный/устаревший/с лишними символами).")
        raise
    finally:
        await bot.session.close()

asyncio.run(main())
