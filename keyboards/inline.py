from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from typing import Dict

def get_confirmation_keyboard(item_id: str) -> InlineKeyboardMarkup:
    """Create confirmation keyboard for purchase."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Підтвердити", callback_data=f"confirm_purchase:{item_id}"),
                InlineKeyboardButton(text="❌ Скасувати", callback_data="cancel_purchase")
            ]
        ]
    )

def get_items_keyboard(items: Dict) -> InlineKeyboardMarkup:
    """Create keyboard with buy buttons for each item."""
    keyboard = []
    for item_id, item in items.items():
        keyboard.append([
            InlineKeyboardButton(
                text=f"🛒 Купити {item['name']} за {item['price']} ⭐",
                callback_data=f"buy_item:{item_id}"
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
