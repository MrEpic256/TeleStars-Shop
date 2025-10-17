from aiogram import types
from aiogram.types import CallbackQuery
from storage.json_storage import JsonStorage
from config import ITEMS
from keyboards.inline import get_confirmation_keyboard, get_items_keyboard
from models.transaction import Transaction
from locales import get_text, get_user_language, get_item_name, get_item_description
from datetime import datetime
import uuid

user_storage = JsonStorage("users")
transaction_storage = JsonStorage("transactions")

async def cmd_balance(message: types.Message):
    lang = get_user_language(user_storage, message.from_user.id)
    user_data = user_storage.get(str(message.from_user.id)) or {"stars": 0, "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0
    await message.answer(
        get_text(lang, "balance_message", stars=user_data['stars'], accumulated_stars=user_data['accumulated_stars'])
    )

async def cmd_items(message: types.Message):
    lang = get_user_language(user_storage, message.from_user.id)
    items_list = "\n\n".join([
        f"{get_item_name(lang, item_id)}\n"
        f"💰 {get_text(lang, 'price_label')}: {item['price']} ⭐\n"
        f"📝 {get_item_description(lang, item_id)}"
        for item_id, item in ITEMS.items()
    ])
    
    await message.answer(
        get_text(lang, "items_title") + "\n\n" + items_list,
        reply_markup=get_items_keyboard(ITEMS, lang)
    )

async def process_buy_item(callback: CallbackQuery):
    lang = get_user_language(user_storage, callback.from_user.id)
    item_id = callback.data.split(':')[1]
    if item_id not in ITEMS:
        await callback.answer(get_text(lang, "item_not_found"), show_alert=True)
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(callback.from_user.id)) or {"stars": 0, "inventory": [], "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0

    if user_data["stars"] < item["price"]:
        await callback.answer(get_text(lang, "not_enough_stars"), show_alert=True)
        return

    await callback.message.edit_text(
        get_text(lang, "confirm_purchase", 
                 name=get_item_name(lang, item_id), 
                 price=item['price'], 
                 balance=user_data['stars'], 
                 remaining=user_data['stars'] - item['price']),
        reply_markup=get_confirmation_keyboard(item_id, lang)
    )
    await callback.answer()

async def cmd_buy(message: types.Message):
    command_parts = message.text.split()
    if len(command_parts) != 2:
        await message.answer("Використовуйте: /buy <item_id>")
        return

    item_id = command_parts[1]
    if item_id not in ITEMS:
        await message.answer("Предмет не знайдено!")
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(message.from_user.id)) or {"stars": 0, "inventory": [], "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0

    if user_data["stars"] < item["price"]:
        await message.answer("Недостатньо зірок для покупки!")
        return

    await message.answer(
        f"Ви впевнені, що хочете купити {item['name']}?\n"
        f"💰 Ціна: {item['price']} ⭐\n"
        f"💫 Ваш поточний баланс: {user_data['stars']} ⭐\n"
        f"🔄 Залишиться після покупки: {user_data['stars'] - item['price']} ⭐\n"
        f"🌟 Ви отримаєте 1 зірку за цю покупку!",
        reply_markup=get_confirmation_keyboard(item_id)
    )

async def process_purchase_confirmation(callback: CallbackQuery):
    lang = get_user_language(user_storage, callback.from_user.id)
    action, item_id = callback.data.split(":")
    
    if item_id not in ITEMS:
        await callback.answer(get_text(lang, "item_not_found"), show_alert=True)
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(callback.from_user.id)) or {"stars": 0, "inventory": [], "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0

    if user_data["stars"] < item["price"]:
        await callback.answer(get_text(lang, "not_enough_stars"), show_alert=True)
        return

    # Process the purchase
    user_data["stars"] -= item["price"]
    user_data["accumulated_stars"] += 1  # Add 1 star for each purchase
    if "inventory" not in user_data:
        user_data["inventory"] = []
    user_data["inventory"].append(item_id)
    user_storage.set(str(callback.from_user.id), user_data)

    # Record the transaction
    transaction = Transaction(
        id=str(uuid.uuid4()),
        user_id=callback.from_user.id,
        item_id=item_id,
        item_name=get_item_name(lang, item_id),
        price=item["price"],
        timestamp=datetime.now()
    )
    transaction_storage.set(transaction.id, transaction.to_dict())

    # Send confirmation with contact information
    await callback.message.edit_text(
        get_text(lang, "purchase_success", 
                 name=get_item_name(lang, item_id), 
                 balance=user_data['stars'], 
                 accumulated_stars=user_data['accumulated_stars'])
    )
    await callback.answer()

async def process_purchase_cancellation(callback: CallbackQuery):
    lang = get_user_language(user_storage, callback.from_user.id)
    await callback.message.edit_text(get_text(lang, "purchase_cancelled"))
    await callback.answer()

async def cmd_history(message: types.Message):
    """Show user's transaction history."""
    lang = get_user_language(user_storage, message.from_user.id)
    transactions = transaction_storage.get_all()
    user_transactions = [
        Transaction.from_dict(tx_id, tx_data)
        for tx_id, tx_data in transactions.items()
        if tx_data["user_id"] == message.from_user.id
    ]
    
    if not user_transactions:
        await message.answer(get_text(lang, "no_history"))
        return

    history_text = get_text(lang, "history_title")
    for tx in sorted(user_transactions, key=lambda x: x.timestamp, reverse=True):
        history_text += (
            f"🛍️ {tx.item_name}\n"
            f"💰 {get_text(lang, 'price_label')}: {tx.price} ⭐\n"
            f"📅 {tx.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        )

    await message.answer(history_text)

# Button handlers (same as command handlers but for text messages)
async def handle_items_button(message: types.Message):
    """Handle Items button press."""
    await cmd_items(message)

async def handle_balance_button(message: types.Message):
    """Handle Balance button press."""
    await cmd_balance(message)

async def handle_history_button(message: types.Message):
    """Handle History button press."""
    await cmd_history(message)
