from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

menyu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📅 Bugungi kurs"), KeyboardButton(text="🧮 Kalkulyator")]
    ], resize_keyboard=True
)


def Maxsulotlar(response):
    buttons = ReplyKeyboardBuilder()
    for name in response:
        buttons.add(KeyboardButton(text=f"{name}"))
    buttons.add(KeyboardButton(text="ortga ⬅️"))
    buttons.adjust(2)
    return buttons.as_markup(resize_keyboard=True)