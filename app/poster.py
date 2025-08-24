import asyncio
from .schemas import IncomingPost
from .formatters import render_message
from .services.telegram import send_to_telegram
from .services.vk import send_to_vk_sync

async def post_now(data: IncomingPost) -> None:
    """Сразу публикуем и в TG, и в VK."""
    text = render_message(data)
    await asyncio.gather(
        send_to_telegram(text, image_url=str(data.image) if data.image else None),
        asyncio.to_thread(send_to_vk_sync, text, str(data.image) if data.image else None),
        return_exceptions=False,
    )
