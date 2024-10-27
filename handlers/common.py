from aiogram import types

async def cmd_start(message: types.Message):
    await message.answer(
        "Вітаю! Я бот для продажу віртуальних предметів за зірки.\n"
        "Використовуйте /items для перегляду доступних предметів\n"
        "Використовуйте /balance для перевірки балансу"
    )

async def cmd_help(message: types.Message):
    await message.answer(
        "Доступні команди:\n"
        "/items - Показати доступні предмети\n"
        "/balance - Перевірити баланс\n"
        "/buy <item_id> - Купити предмет\n"
        "/history - Показати історію покупок\n"
        "/help - Показати це повідомлення"
    )
