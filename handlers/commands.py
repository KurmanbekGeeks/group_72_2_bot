from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
from handlers import buttons
from database import db 

router_commands = Router()

@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?', reply_markup=buttons.main_buttons)


@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')
    

@router_commands.callback_query(F.data == 'mem')
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile('media/image.png')
    await call.message.answer_photo(photo=photo, caption='описание')


@router_commands.message(Command('products'))
async def get_products(message: Message):
    products = await db.get_products_db()

    for name, price, description, category, product_id, photo in products:
        await message.answer_photo(photo=photo, 
                                   caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}", 
                                   reply_markup=buttons.product_actions(product_id=product_id))