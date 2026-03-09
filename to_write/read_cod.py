from aiogram import Router, F
from aiogram.types import Message
import requests
from aiogram.fsm.context import FSMContext
from state.state import State_Chaqir
from buttons.reply_button.button import menyu,Maxsulotlar
from datetime import datetime
date_str = datetime.now().strftime("%d.%m.%Y")

write_router = Router()

liss = ["USD","RUB","EUR","TRY","KZT"]

@write_router.message(F.text == "📅 Bugungi kurs")
async def OrtgaBot(message: Message):
    text = f"📅 {date_str}\n\n"
    for i in liss:
        url = f"https://v6.exchangerate-api.com/v6/6737f91613e344832e955b1f/pair/{i}/UZS"
        response = requests.get(url)
        data = response.json()
        rounded_number = round(data.get('conversion_rate'), 2)
        text += f"1 {data.get('base_code')} = <b>{rounded_number}</b> {data.get('target_code')}\n"
    await message.answer(text,parse_mode='HTML',reply_markup=menyu)


lis = ["USD","RUB","EUR","TRY","KZT ","UZS"]

@write_router.message(F.text == "ortga ⬅️")
async def OrtgaBot(message: Message):
    await message.answer("ortga ⬅️", reply_markup=menyu)


@write_router.message(F.text=="🧮 Kalkulyator")
async def Kal_bot(message: Message,state:FSMContext):
    await message.answer("🧮 Qaysi valyutadan o'tkazasiz?",reply_markup=Maxsulotlar(lis))
    await state.set_state(State_Chaqir.key)

@write_router.message(F.text,State_Chaqir.key)
async def Kal_bot(message: Message, state:FSMContext):
    name = message.text
    await state.update_data(name=name)
    await message.answer("🧮 Qaysi valyutaga o'tkazasiz?")
    await state.set_state(State_Chaqir.vols) 


@write_router.message(F.text,State_Chaqir.vols)
async def Kal_bot(message: Message, state:FSMContext):
    val = message.text
    data = await state.get_data()
    name = data.get('name')
    await state.update_data(val=val)
    await message.answer(f"{name} ➡️ {val}\nSummani kiriting (faqat raqam):")
    await state.set_state(State_Chaqir.hisob) 


@write_router.message(F.text,State_Chaqir.hisob)
async def Valuta_bot(messaga: Message,state:FSMContext):
    text = messaga.text
    data = await state.get_data()
    name = data.get('name')
    val = data.get('val')
    url = f"https://v6.exchangerate-api.com/v6/6737f91613e344832e955b1f/pair/{name}/{val}"
    response = requests.get(url)
    data = response.json()
    rounded_number = int(text)*data.get('conversion_rate')
    formatted_number = "{:,.2f}".format(rounded_number).replace(",", ".")
    await messaga.answer(f"Natija: \n{data.get('base_code')} = <b>{formatted_number}</b> {data.get('target_code')} TENG",parse_mode='HTML')
    await messaga.answer("🏠 Asosiy menyu:",reply_markup=menyu)