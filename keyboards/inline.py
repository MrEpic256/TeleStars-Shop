from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from typing import Dict

def get_confirmation_keyboard(item_id: str, lang: str = "uk") -> InlineKeyboardMarkup:
    """Create confirmation keyboard for purchase."""
    from locales import get_text
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=get_text(lang, "confirm_button"), callback_data=f"confirm_purchase:{item_id}"),
                InlineKeyboardButton(text=get_text(lang, "cancel_button"), callback_data="cancel_purchase")
            ]
        ]
    )

def get_items_keyboard(items: Dict, lang: str = "uk") -> InlineKeyboardMarkup:
    """Create keyboard with buy buttons for each item."""
    from locales import get_text, get_item_name
    keyboard = []
    for item_id, item in items.items():
        keyboard.append([
            InlineKeyboardButton(
                text=get_text(lang, "buy_button", name=get_item_name(lang, item_id), price=item['price']),
                callback_data=f"buy_item:{item_id}"
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def get_language_keyboard() -> InlineKeyboardMarkup:
    """Create language selection keyboard."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇺🇦 Українська", callback_data="lang_uk"),
                InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")
            ],
            [
                InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
                InlineKeyboardButton(text="🇩🇪 Deutsch", callback_data="lang_de")
            ]
        ]
    )
