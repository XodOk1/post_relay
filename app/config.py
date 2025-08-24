# app/config.py
import os
from dotenv import load_dotenv, find_dotenv


env = find_dotenv(".env", usecwd=True)
if env:
    load_dotenv(env, override=False)


env_local = find_dotenv(".env.local", usecwd=True)
if env_local:
    load_dotenv(env_local, override=True)

class Settings:
    # Telegram
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    TELEGRAM_TARGET_CHAT_ID: str = os.getenv("TELEGRAM_TARGET_CHAT_ID", "")

    # Входящий вебхук (если хочешь простую проверку секрета)
    WEBHOOK_SECRET: str = os.getenv("WEBHOOK_SECRET", "")
    
     # VK
    VK_ACCESS_TOKEN: str = os.getenv("VK_ACCESS_TOKEN", "")
    VK_GROUP_ID: str = os.getenv("VK_GROUP_ID", "")  # без минуса, просто 123456
    VK_API_VERSION: str = os.getenv("VK_API_VERSION", "5.199")
    
    
    # PUBLIC_BASE_URL: str = os.getenv("PUBLIC_BASE_URL", "")
    # TIMEZONE: str = os.getenv("TIMEZONE", "UTC")       # <— нужно для планировщика :contentReference[oaicite:4]{index=4}
    # DB_PATH: str = os.getenv("DB_PATH", "queue.db")    # <— путь к SQLite-файлу # оставь пустым, если вебхук не нужен сейчас

settings = Settings()
