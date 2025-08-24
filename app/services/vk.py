# app/services/vk.py
import mimetypes
import os
import requests
from typing import Optional
from ..config import settings
from ..formatters import render_message_plain

VK_API = "https://api.vk.com/method"

class VKError(RuntimeError):
    pass

def _vk_call(method: str, **params):
    params.update({
        "access_token": settings.VK_ACCESS_TOKEN,
        "v": settings.VK_API_VERSION,
    })
    r = requests.post(f"{VK_API}/{method}", params=params, timeout=20)
    data = r.json()
    if "error" in data:
        raise VKError(str(data["error"]))
    return data["response"]

def _upload_wall_photo(group_id: int, image_url: str):
    # 1) Получаем upload_url
    resp = _vk_call("photos.getWallUploadServer", group_id=group_id)
    upload_url = resp["upload_url"]

    # 2) Скачиваем картинку
    img_resp = requests.get(image_url, timeout=20)
    img_resp.raise_for_status()
    # попытка угадать mimetype
    filename = os.path.basename(image_url.split("?")[0]) or "image.jpg"
    mime, _ = mimetypes.guess_type(filename)
    if not mime:
        mime = "image/jpeg"

    # 3) Грузим на upload_url
    up = requests.post(
        upload_url,
        files={"photo": (filename, img_resp.content, mime)},
        timeout=40,
    ).json()

    # 4) Сохраняем фото в альбом группы
    saved = _vk_call(
        "photos.saveWallPhoto",
        group_id=group_id,
        photo=up["photo"],
        server=up["server"],
        hash=up["hash"],
    )
    # возвращаем attachment вида "photo{owner_id}_{id}"
    photo = saved[0]
    return f"photo{photo['owner_id']}_{photo['id']}"

def send_to_vk_sync(text_html: str, image_url: Optional[str] = None) -> None:
    """
    Публикуем на стене группы. owner_id = -GROUP_ID, from_group=1.
    ВК сам проглотит HTML как обычный текст; если хочешь, можно передавать plain.
    """
    if not settings.VK_ACCESS_TOKEN:
        raise RuntimeError("VK_ACCESS_TOKEN не задан")
    if not settings.VK_GROUP_ID:
        raise RuntimeError("VK_GROUP_ID не задан")

    group_id = int(settings.VK_GROUP_ID)
    owner_id = -group_id  # отрицательный id = стена сообщества

    attachments = None
    if image_url:
        try:
            attachments = _upload_wall_photo(group_id, image_url)
        except Exception as e:
            # Отправим без фото, но не упадём
            attachments = None

    # На всякий — отправим plain-текст (без тегов)
    message = text_html  # можно заменить на render_message_plain(..) если надо строго без HTML
    params = {
        "owner_id": owner_id,
        "from_group": 1,
        "message": message,
    }
    if attachments:
        params["attachments"] = attachments

    _vk_call("wall.post", **params)
