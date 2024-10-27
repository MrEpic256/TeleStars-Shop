from aiogram import types
from aiogram.types import CallbackQuery
from storage.json_storage import JsonStorage
from config import ITEMS
from keyboards.inline import get_confirmation_keyboard, get_items_keyboard
from models.transaction import Transaction
from datetime import datetime
import uuid

user_storage = JsonStorage("users")
transaction_storage = JsonStorage("transactions")

async def cmd_balance(message: types.Message):
    user_data = user_storage.get(str(message.from_user.id)) or {"stars": 0, "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0
    await message.answer(
        f"💫 Ваш баланс: {user_data['stars']} ⭐\n"
        f"🌟 Накопичено зірок: {user_data['accumulated_stars']}"
    )

async def cmd_items(message: types.Message):
    items_list = "\n\n".join([
        f"{item['name']}\n"
        f"💰 Ціна: {item['price']} ⭐\n"
        f"📝 Опис: {item['description']}"
        for item_id, item in ITEMS.items()
    ])
    
    await message.answer(
        "🛍️ Доступні предмети:\n\n" + items_list,
        reply_markup=get_items_keyboard(ITEMS)
    )

async def process_buy_item(callback: CallbackQuery):
    item_id = callback.data.split(':')[1]
    if item_id not in ITEMS:
        await callback.answer("Предмет не знайдено!", show_alert=True)
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(callback.from_user.id)) or {"stars": 0, "inventory": [], "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0

    if user_data["stars"] < item["price"]:
        await callback.answer("Недостатньо зірок для покупки!", show_alert=True)
        return

    await callback.message.edit_text(
        f"Ви впевнені, що хочете купити {item['name']}?\n"
        f"💰 Ціна: {item['price']} ⭐\n"
        f"💫 Ваш поточний баланс: {user_data['stars']} ⭐\n"
        f"🔄 Залишиться після покупки: {user_data['stars'] - item['price']} ⭐\n"
        f"🌟 Ви отримаєте 1 зірку за цю покупку!",
        reply_markup=get_confirmation_keyboard(item_id)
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
    action, item_id = callback.data.split(":")
    
    if item_id not in ITEMS:
        await callback.answer("Предмет не знайдено!", show_alert=True)
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(callback.from_user.id)) or {"stars": 0, "inventory": [], "accumulated_stars": 0}
    if "accumulated_stars" not in user_data:
        user_data["accumulated_stars"] = 0

    if user_data["stars"] < item["price"]:
        await callback.answer("Недостатньо зірок для покупки!", show_alert=True)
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
        item_name=item["name"],
        price=item["price"],
        timestamp=datetime.now()
    )
    transaction_storage.set(transaction.id, transaction.to_dict())

    # Send confirmation with contact information
    await callback.message.edit_text(
        f"✅ Успішна покупка {item['name']}!\n"
        f"💫 Залишок балансу: {user_data['stars']} ⭐\n"
        f"🌟 Накопичено зірок: {user_data['accumulated_stars']}\n\n"
        f"📞 Контактна інформація:\n"
        f"📱 Telegram: @MetroEpicShop123_bot\n"
        f"📧 Email: support@metroshop.com\n"
        f"⏰ Час роботи: 24/7\n\n"
        f"❗ Збережіть цю інформацію для подальшої підтримки"
    )
    await callback.answer()

async def process_purchase_cancellation(callback: CallbackQuery):
    await callback.message.edit_text("❌ Покупку скасовано.")
    await callback.answer()

async def cmd_history(message: types.Message):
    """Show user's transaction history."""
    transactions = transaction_storage.get_all()
    user_transactions = [
        Transaction.from_dict(tx_id, tx_data)
        for tx_id, tx_data in transactions.items()
        if tx_data["user_id"] == message.from_user.id
    ]
    
    if not user_transactions:
        await message.answer("У вас поки немає історії покупок.")
        return

    history_text = "📜 Історія ваших покупок:\n\n"
    for tx in sorted(user_transactions, key=lambda x: x.timestamp, reverse=True):
        history_text += (
            f"🛍️ {tx.item_name}\n"
            f"💰 Ціна: {tx.price} ⭐\n"
            f"📅 Дата: {tx.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        )

    await message.answer(history_text)
