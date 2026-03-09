import asyncio
import logging
from aiogram import Dispatcher, Bot, F
from token_API.token_API import token_api
from hendlers.start import start_router
from to_write.read_cod import write_router

bot = Bot(token=token_api)
logging.basicConfig(level=logging.INFO)
dp=Dispatcher()

async def main():
    dp.include_router(start_router)
    dp.include_router(write_router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except:
        print("tugadi")










