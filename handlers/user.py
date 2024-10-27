from aiogram import types
from aiogram.types import CallbackQuery
from storage.json_storage import JsonStorage
from config import ITEMS
from keyboards.inline import get_confirmation_keyboard

user_storage = JsonStorage("users")

async def cmd_balance(message: types.Message):
    user_data = user_storage.get(str(message.from_user.id)) or {"stars": 0}
    await message.answer(f"Ваш баланс: {user_data['stars']} ⭐")

async def cmd_items(message: types.Message):
    items_list = "\n\n".join([
        f"{item['name']}\n"
        f"Ціна: {item['price']} ⭐\n"
        f"Опис: {item['description']}\n"
        f"ID для покупки: {item_id}"
        for item_id, item in ITEMS.items()
    ])
    
    await message.answer(
        "Доступні предмети:\n\n" + items_list + 
        "\n\nДля покупки використовуйте команду /buy <id>"
    )

async def cmd_buy(message: types.Message):
    args = message.get_args().split()
    if not args:
        await message.answer("Використовуйте: /buy <item_id>")
        return

    item_id = args[0]
    if item_id not in ITEMS:
        await message.answer("Предмет не знайдено!")
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(message.from_user.id)) or {"stars": 0, "inventory": []}

    if user_data["stars"] < item["price"]:
        await message.answer("Недостатньо зірок для покупки!")
        return

    # Show confirmation message with inline keyboard
    await message.answer(
        f"Ви впевнені, що хочете купити {item['name']}?\n"
        f"Ціна: {item['price']} ⭐\n"
        f"Ваш поточний баланс: {user_data['stars']} ⭐\n"
        f"Залишиться після покупки: {user_data['stars'] - item['price']} ⭐",
        reply_markup=get_confirmation_keyboard(item_id)
    )

async def process_purchase_confirmation(callback: CallbackQuery):
    # Extract item_id from callback data
    action, item_id = callback.data.split(":")
    
    if item_id not in ITEMS:
        await callback.answer("Предмет не знайдено!", show_alert=True)
        return

    item = ITEMS[item_id]
    user_data = user_storage.get(str(callback.from_user.id)) or {"stars": 0, "inventory": []}

    # Recheck if user still has enough stars
    if user_data["stars"] < item["price"]:
        await callback.answer("Недостатньо зірок для покупки!", show_alert=True)
        return

    # Process the purchase
    user_data["stars"] -= item["price"]
    if "inventory" not in user_data:
        user_data["inventory"] = []
    user_data["inventory"].append(item_id)
    user_storage.set(str(callback.from_user.id), user_data)

    # Update the message and show success
    await callback.message.edit_text(
        f"✅ Успішна покупка {item['name']}!\n"
        f"Залишок балансу: {user_data['stars']} ⭐"
    )
    await callback.answer()

async def process_purchase_cancellation(callback: CallbackQuery):
    await callback.message.edit_text("❌ Покупку скасовано.")
    await callback.answer()
