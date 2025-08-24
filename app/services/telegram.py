from typing import Optional
from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest
from ..config import settings
from aiogram.client.default import DefaultBotProperties


# _bot_instance: Optional[Bot] = None
_bot_instance = Bot(token=settings.BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))

def get_bot() -> Bot:
    global _bot_instance
    if _bot_instance is None:
        if not settings.BOT_TOKEN:
            raise RuntimeError("BOT_TOKEN не задан")
        _bot_instance = Bot(token=settings.BOT_TOKEN, parse_mode="HTML")
    return _bot_instance

async def send_to_telegram(text_html: str, image_url: Optional[str] = None) -> None:
    chat_id = settings.TELEGRAM_TARGET_CHAT_ID
    if not chat_id:
        raise RuntimeError("TELEGRAM_TARGET_CHAT_ID не задан")

    bot = get_bot()
    if image_url:
        caption = text_html if len(text_html) <= 1024 else text_html[:1021] + "…"
        try:
            await bot.send_photo(chat_id=chat_id, photo=image_url, caption=caption)
        except TelegramBadRequest:
            await bot.send_message(chat_id=chat_id, text=text_html)
    else:
        await bot.send_message(chat_id=chat_id, text=text_html)
