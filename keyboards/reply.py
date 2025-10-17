from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from locales import get_text

def get_main_keyboard(lang: str = "uk") -> ReplyKeyboardMarkup:
    """Create main menu keyboard with buttons."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=get_text(lang, "btn_items")),
                KeyboardButton(text=get_text(lang, "btn_balance"))
            ],
            [
                KeyboardButton(text=get_text(lang, "btn_history")),
                KeyboardButton(text=get_text(lang, "btn_language"))
            ]
        ],
        resize_keyboard=True
    )
