from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons
from database import db 


class EditProducts(StatesGroup):
    field = State()
    new_value = State()

router_fsm_edit = Router()

# edit:1009
# edit:100
# edit:2323
# edit 1009

@router_fsm_edit.callback_query(F.data.startswith('edit:'))
async def edit_start(call: CallbackQuery, state: FSMContext):
    product_id = call.data.split(':')[1]
    print(product_id)
    await state.update_data(product_id=product_id)
    await call.message.answer('Что меняем?', reply_markup=buttons.edit_fields)
    await call.answer()
    await state.set_state(EditProducts.field)

# field_name
# name

@router_fsm_edit.callback_query(EditProducts.field, F.data.startswith('field_'))
async def edit_field(call: CallbackQuery, state: FSMContext):
    field = call.data.removeprefix('field_')
    await state.update_data(field=field)
    await call.message.answer('Введите новое значения для поля:')
    await call.answer()
    await state.set_state(EditProducts.new_value)


@router_fsm_edit.message(EditProducts.new_value, F.text)
async def edit_save(message: Message, state: FSMContext):
    data = await state.get_data()

    if data['field'] == 'price' and not message.text.isdigit():
        await message.answer('Цена должна быть числом. Попробуйте еще раз')
        return
    else:
        await db.update_product_db(field=data['field'], value=message.text, product_id=data['product_id'])
        await message.answer('товар обновлен')
        await state.clear()