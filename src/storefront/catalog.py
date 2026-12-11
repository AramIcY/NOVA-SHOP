import flet as ft


PURPLE = "#5B55E7"
DARK = "#171A2B"
BG = "#F7F7FC"
WHITE = "#FFFFFF"
MUTED = "#85859A"
GREEN = "#20A779"
BORDER = "#EAEAF3"

PRODUCTS = [
    {"id": 1, "name": "گوشی موبایل شیائومی Redmi Note 14", "price": 19990000, "old_price": 22990000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500", "discount": "۱۳٪", "category": "موبایل"},
    {"id": 2, "name": "لپ‌تاپ ایسوس Vivobook 15", "price": 29990000, "old_price": 32990000, "rating": "4.7", "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500", "discount": "۹٪", "category": "لپ‌تاپ"},
    {"id": 3, "name": "ساعت هوشمند Galaxy Watch 7", "price": 14990000, "old_price": 16990000, "rating": "4.9", "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500", "discount": "۱۲٪", "category": "ساعت هوشمند"},
    {"id": 4, "name": "هدفون بلوتوثی AirPods Pro", "price": 8499000, "old_price": 9999000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=500", "discount": "۱۵٪", "category": "هدفون"},
    {"id": 5, "name": "هدفون بی‌سیم حرفه‌ای", "price": 24990000, "old_price": 27990000, "rating": "4.6", "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500", "discount": "۱۰٪", "category": "هدفون"},
    {"id": 6, "name": "گوشی هوشمند سامسونگ", "price": 25990000, "old_price": 28990000, "rating": "4.9", "image": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500", "discount": "۱۰٪", "category": "موبایل"},
    {"id": 7, "name": "لپ‌تاپ لنوو IdeaPad Slim 3", "price": 27990000, "old_price": 30990000, "rating": "4.7", "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500", "discount": "۱۰٪", "category": "لپ‌تاپ"},
    {"id": 8, "name": "گوشی موبایل سامسونگ Galaxy A55", "price": 22990000, "old_price": 25990000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500", "discount": "۱۲٪", "category": "موبایل"},
]

CATEGORIES = [
    ("موبایل", ft.Icons.SMARTPHONE),
    ("لپ‌تاپ", ft.Icons.LAPTOP),
    ("هدفون", ft.Icons.HEADPHONES),
    ("ساعت هوشمند", ft.Icons.WATCH),
    ("لوازم جانبی", ft.Icons.DEVICES),
    ("همه محصولات", ft.Icons.GRID_VIEW),
]


def price_text(value):
    return f"{value: ,} تومان"
