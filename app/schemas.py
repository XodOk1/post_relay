# app/schemas.py
from typing import Optional, Literal
from pydantic import BaseModel, HttpUrl

class IncomingPost(BaseModel):
    """
    Ожидаемый JSON:
    {
      "title": "Название товара",
      "link": "https://example.com/item",
      "description": "Короткое описание",
      "price": 1990.0,
      "image": "https://example.com/img.jpg"   # можно опустить
    }
    """
    
    title: str
    link: HttpUrl
    description: Optional[str] = None
    price: Optional[float] = None
    image: Optional[HttpUrl] = None
    
