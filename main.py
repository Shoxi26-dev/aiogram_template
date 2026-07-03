from os import getenv
from dotenv import load_dotenv

import logging

from app.db.models import start_running
from app.handlers.book import router as book_router
from app.utils.logger_config import setup_logger


import asyncio

from aiogram import Bot, Dispatcher
from app.handlers.start import router as start_router
from app.handlers.menu import router as menu_router


load_dotenv()
TOKEN = getenv('BOT_TOKEN') or ''
setup_logger()
logger = logging.getLogger(__name__)


dp = Dispatcher()
dp.include_routers(start_router, book_router,menu_router)




async def main():
    await start_running()

    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.debug('hi')
    asyncio.run(main())
