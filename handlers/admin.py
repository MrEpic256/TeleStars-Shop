from aiogram import types
from config import ADMIN_IDS
from storage.json_storage import JsonStorage

user_storage = JsonStorage("users")

def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS

async def cmd_give_stars(message: types.Message):
    if not is_admin(message.from_user.id):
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

async def cmd_admin_help(message: types.Message):
    if not is_admin(message.from_user.id):
        return

    await message.answer(
        "Команди адміністратора:\n"
        "/give_stars <user_id> <amount> - Додати зірки користувачу\n"
        "/admin_stats - Подивитись статистику"
    )

async def cmd_admin_stats(message: types.Message):
    if not is_admin(message.from_user.id):
        return

    users = user_storage.get_all()
    total_users = len(users)
    total_stars = sum(user.get("stars", 0) for user in users.values())
    
    await message.answer(
        f"Статистика:\n"
        f"Всього користувачів: {total_users}\n"
        f"Всього зірок в обігу: {total_stars}"
    )
