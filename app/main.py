import asyncio

from decouple import config

from aiogram import Dispatcher, Bot, types
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from services import commands
from handlers import up_router, ap_router
from utils import logger

ALLOWED_UPDATES=['message', 'callback_query']

async def main():
    storage = MemoryStorage()
    dp = Dispatcher()
    bot = Bot(token=config('TOKEN'), default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    dp.include_router(up_router)
    dp.include_router(ap_router)
    
    await bot.set_my_commands(commands=commands, scope=types.BotCommandScopeAllPrivateChats())
    
    await bot.delete_webhook(drop_pending_updates=True)
    
    await dp.start_polling(bot, allowed_updates=ALLOWED_UPDATES)
    
if __name__ == "__main__":
    logger.info("Бот запустился")
    asyncio.run(main())