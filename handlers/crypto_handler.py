from aiogram import types, Router

from callbacks import CryptoClick
from modules.check_price import check_price
from keyboards.get_back_menu import get_back_menu_keyboard

router = Router()


@router.callback_query(CryptoClick.filter())
async def select_crypto(callback: types.CallbackQuery, callback_data: CryptoClick):
    name = callback_data.name
    result = check_price(name)

    await callback.message.edit_text(
        result,
        reply_markup=get_back_menu_keyboard()
    )
    await callback.answer()
