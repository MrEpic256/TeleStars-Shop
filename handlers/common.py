from aiogram import types
from aiogram.types import CallbackQuery
from storage.json_storage import JsonStorage
from locales import get_text, get_user_language, set_user_language
from keyboards.inline import get_language_keyboard
from keyboards.reply import get_main_keyboard

user_storage = JsonStorage("users")

async def cmd_start(message: types.Message):
    lang = get_user_language(user_storage, message.from_user.id)
    await message.answer(
        get_text(lang, "start_message"),
        reply_markup=get_main_keyboard(lang)
    )

async def cmd_help(message: types.Message):
    lang = get_user_language(user_storage, message.from_user.id)
    await message.answer(get_text(lang, "help_message"))

async def cmd_language(message: types.Message):
    lang = get_user_language(user_storage, message.from_user.id)
    await message.answer(
        get_text(lang, "language_select"),
        reply_markup=get_language_keyboard()
    )

async def process_language_selection(callback: CallbackQuery):
    lang_code = callback.data.split('_')[1]  # lang_uk -> uk
    set_user_language(user_storage, callback.from_user.id, lang_code)
    await callback.message.edit_text(get_text(lang_code, "language_changed"))
    await callback.answer()
    
    # Send new keyboard with updated language
    await callback.message.answer(
        get_text(lang_code, "start_message"),
        reply_markup=get_main_keyboard(lang_code)
    )
