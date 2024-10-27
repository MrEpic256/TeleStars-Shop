import asyncio
import structlog
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from config import BOT_TOKEN
from handlers import common, user, admin

# Configure logging
logger = structlog.get_logger()

# Initialize bot and dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def register_handlers():
    # Common handlers
    dp.message.register(common.cmd_start, Command('start'))
    dp.message.register(common.cmd_help, Command('help'))
    
    # User handlers
    dp.message.register(user.cmd_balance, Command('balance'))
    dp.message.register(user.cmd_items, Command('items'))
    dp.message.register(user.cmd_buy, Command('buy'))
    dp.message.register(user.cmd_history, Command('history'))
    
    # Purchase handlers
    dp.callback_query.register(
        user.process_buy_item,
        F.data.startswith("buy_item:")
    )
    dp.callback_query.register(
        user.process_purchase_confirmation,
        F.data.startswith("confirm_purchase:")
    )
    dp.callback_query.register(
        user.process_purchase_cancellation,
        F.data == "cancel_purchase"
    )
    
    # Admin handlers
    dp.message.register(admin.cmd_give_stars, Command('give_stars'))
    dp.message.register(admin.cmd_admin_help, Command('admin_help'))
    dp.message.register(admin.cmd_admin_stats, Command('admin_stats'))
    dp.message.register(admin.cmd_sales_analytics, Command('sales_analytics'))
    dp.message.register(admin.cmd_item_performance, Command('item_performance'))
    
    # Owner handlers
    dp.message.register(admin.cmd_credit_stars_bulk, Command('credit_stars_bulk'))
    dp.message.register(admin.cmd_set_stars, Command('set_stars'))

async def main():
    logger.info("Starting bot")
    register_handlers()
    await dp.start_polling(bot, skip_updates=True)

if __name__ == '__main__':
    asyncio.run(main())
