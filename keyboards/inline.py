from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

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
