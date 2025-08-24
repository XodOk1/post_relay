# app/formatters.py
from html import escape
from .schemas import IncomingPost


def render_message(data: IncomingPost) -> str:
    """HTML-текст (подходит для TG caption и сообщения; VK примет как обычный текст)."""
    parts = [f"<b>{escape(data.title)}</b>"]
    if data.description:
        parts.append(escape(data.description))
    if data.price is not None:
        # :g — без лишних нулей
        parts.append(f"Цена: {data.price:g}")
    parts.append(escape(str(data.link)))
    return "\n".join(parts)


# def render_message(data: IncomingPost) -> str:
#     """Делает красивый текст сообщения (для TG/VK) из входных полей."""
#     parts = [f"<b>{data.title}</b>"]
#     if data.description:
#         parts.append(data.description)
#     if data.price is not None:
#         parts.append(f"Цена: {data.price:g}")
#     parts.append(str(data.url))
#     return "\n".join(parts)

def render_message_plain(data: IncomingPost) -> str:
    """Плоский текст без HTML — на всякий случай, но VK умеет и так, и так."""
    parts = [data.title]
    if data.description:
        parts.append(data.description)
    if data.price is not None:
        parts.append(f"Цена: {data.price:g}")
    parts.append(str(data.link))
    return "\n".join(parts)
