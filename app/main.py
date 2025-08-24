# app/main.py
from aiogram import Dispatcher, Router
from aiogram.types import Update, Message
from .config import settings
from aiogram import Bot, F
from fastapi import Request, HTTPException
from aiogram.client.default import DefaultBotProperties
from fastapi import FastAPI, Header, HTTPException
from .schemas import IncomingPost
from .poster import post_now



app = FastAPI(title="Simple Poster")
bot = Bot(token=settings.BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()
router = Router()

@router.message(F.text == "/start")
async def cmd_start(msg: Message):
    await msg.answer("Привет! Я живу внутри FastAPI + aiogram 😊")

@router.message(F.text == "/help")
async def cmd_help(msg: Message):
    await msg.answer("Доступные команды: /start, /help")
    
dp.include_router(router)

@app.post("/ingest")
async def ingest(item: IncomingPost, x_webhook_secret: str | None = Header(default=None)):
    # Простая защита хендлера секретом (опционально)
    if settings.WEBHOOK_SECRET and x_webhook_secret != settings.WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Forbidden")
    await post_now(item)
    return {"ok": True}

@app.post("/telegram/webhook")
async def telegram_webhook(request: Request, secret: str = ""):
    if settings.WEBHOOK_SECRET and secret != settings.WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="bad secret")
    update = Update.model_validate(await request.json())
    await dp.feed_update(bot, update)
    return {"ok": True}
