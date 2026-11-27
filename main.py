from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import asyncio
import logging
from decouple import config

token_bot = config("TOKEN")

bot = Bot(token=token_bot)

router = Router()
# =============== Обработчики ===============

@router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?')


@router.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')

# =============== Запуск кода ===============
async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())