from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram import Router
from buttons.reply_button.button import menyu

start_router = Router()

@start_router.message(CommandStart())
async def StartBot(message: Message):
    await message.answer("Assalom alaykum\nValyuta ayirboshlash botiga hush keldingiz!",reply_markup=menyu)