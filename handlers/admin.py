from aiogram import types
from config import ADMIN_IDS, OWNER_ID
from storage.json_storage import JsonStorage
from models.analytics import SalesAnalytics
from models.transaction import Transaction

user_storage = JsonStorage("users")
transaction_storage = JsonStorage("transactions")

def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS

def is_owner(user_id: int) -> bool:
    return user_id == OWNER_ID

async def cmd_give_stars(message: types.Message):
    if not is_admin(message.from_user.id) and not is_owner(message.from_user.id):
        return

    args = message.get_args().split()
    if len(args) != 2:
        await message.answer("Використовуйте: /give_stars <user_id> <amount>")
        return

    try:
        target_user_id, amount = args[0], int(args[1])
        user_data = user_storage.get(target_user_id) or {"stars": 0, "inventory": []}
        user_data["stars"] += amount
        user_storage.set(target_user_id, user_data)
        await message.answer(f"Додано {amount} зірок користувачу {target_user_id}")
    except ValueError:
        await message.answer("Неправильний формат кількості зірок")

async def cmd_credit_stars_bulk(message: types.Message):
    """Owner-only command to credit stars to multiple users at once."""
    if not is_owner(message.from_user.id):
        await message.answer("Ця команда доступна тільки для власника бота.")
        return

    args = message.get_args().split()
    if len(args) < 2:
        await message.answer("Використовуйте: /credit_stars_bulk <amount> <user_id1> <user_id2> ...")
        return

    try:
        amount = int(args[0])
        user_ids = args[1:]
        
        for user_id in user_ids:
            user_data = user_storage.get(user_id) or {"stars": 0, "inventory": []}
            user_data["stars"] += amount
            user_storage.set(user_id, user_data)
        
        await message.answer(f"Додано {amount} зірок для {len(user_ids)} користувачів")
    except ValueError:
        await message.answer("Неправильний формат кількості зірок")

async def cmd_set_stars(message: types.Message):
    """Owner-only command to set exact amount of stars for a user."""
    if not is_owner(message.from_user.id):
        await message.answer("Ця команда доступна тільки для власника бота.")
        return

    args = message.get_args().split()
    if len(args) != 2:
        await message.answer("Використовуйте: /set_stars <user_id> <amount>")
        return

    try:
        target_user_id, amount = args[0], int(args[1])
        user_data = user_storage.get(target_user_id) or {"stars": 0, "inventory": []}
        user_data["stars"] = amount
        user_storage.set(target_user_id, user_data)
        await message.answer(f"Встановлено {amount} зірок для користувача {target_user_id}")
    except ValueError:
        await message.answer("Неправильний формат кількості зірок")

async def cmd_admin_help(message: types.Message):
    if not is_admin(message.from_user.id) and not is_owner(message.from_user.id):
        return

    help_text = "Команди адміністратора:\n" \
                "/give_stars <user_id> <amount> - Додати зірки користувачу\n" \
                "/admin_stats - Загальна статистика\n" \
                "/sales_analytics - Детальна аналітика продажів\n" \
                "/item_performance - Статистика по окремим товарам"

    if is_owner(message.from_user.id):
        owner_commands = "\n\nКоманди власника:\n" \
                        "/credit_stars_bulk <amount> <user_id1> <user_id2> ... - Додати зірки декільком користувачам\n" \
                        "/set_stars <user_id> <amount> - Встановити конкретну кількість зірок користувачу"
        help_text += owner_commands

    await message.answer(help_text)

async def cmd_admin_stats(message: types.Message):
    if not is_admin(message.from_user.id) and not is_owner(message.from_user.id):
        return

    users = user_storage.get_all()
    total_users = len(users)
    total_stars = sum(user.get("stars", 0) for user in users.values())
    
    await message.answer(
        f"Загальна статистика:\n"
        f"Всього користувачів: {total_users}\n"
        f"Всього зірок в обігу: {total_stars}"
    )

async def cmd_sales_analytics(message: types.Message):
    if not is_admin(message.from_user.id) and not is_owner(message.from_user.id):
        return

    transactions = transaction_storage.get_all()
    if not transactions:
        await message.answer("Поки що немає жодних транзакцій.")
        return

    analytics = SalesAnalytics.generate_from_transactions(transactions.values())
    
    response = (
        f"📊 Аналітика продажів\n\n"
        f"💰 Загальний дохід: {analytics.total_revenue} ⭐\n"
        f"🛍️ Всього транзакцій: {analytics.total_transactions}\n"
        f"📈 Середній чек: {analytics.total_revenue / analytics.total_transactions:.2f} ⭐\n\n"
        f"🏆 Топ продажів:\n"
    )
    
    sorted_items = sorted(
        analytics.items_sold.values(),
        key=lambda x: x.total_revenue,
        reverse=True
    )
    
    for item in sorted_items:
        response += (
            f"\n{item.item_name}:\n"
            f"└ Продажів: {item.total_sales}\n"
            f"└ Дохід: {item.total_revenue} ⭐\n"
            f"└ Середня ціна: {item.total_revenue / item.total_sales:.2f} ⭐"
        )
    
    await message.answer(response)

async def cmd_item_performance(message: types.Message):
    if not is_admin(message.from_user.id) and not is_owner(message.from_user.id):
        return

    args = message.get_args().split()
    if not args:
        await message.answer("Використовуйте: /item_performance <item_id>")
        return

    item_id = args[0]
    transactions = transaction_storage.get_all()
    
    if not transactions:
        await message.answer("Поки що немає жодних транзакцій.")
        return
    
    item_transactions = [
        tx for tx in transactions.values()
        if tx["item_id"] == item_id
    ]
    
    if not item_transactions:
        await message.answer(f"Немає продажів для товару з ID {item_id}")
        return
    
    total_sales = len(item_transactions)
    total_revenue = sum(tx["price"] for tx in item_transactions)
    item_name = item_transactions[0]["item_name"]
    
    response = (
        f"📊 Статистика продажів {item_name}\n\n"
        f"🛍️ Всього продажів: {total_sales}\n"
        f"💰 Загальний дохід: {total_revenue} ⭐\n"
        f"📈 Середня ціна: {total_revenue / total_sales:.2f} ⭐\n"
    )
    
    await message.answer(response)
