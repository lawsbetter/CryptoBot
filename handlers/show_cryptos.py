from aiogram import Router, types
from aiogram.utils.keyboard import InlineKeyboardBuilder

from callbacks import CryptoClick
from config.cryptos import cryptos

router = Router()


@router.callback_query(lambda c: c.data == "show_cryptos")
async def show_cryptos(callback: types.CallbackQuery):
    builder = InlineKeyboardBuilder()

    for name in cryptos:
        builder.button(
            text=name,
            callback_data=CryptoClick(name=name)
        )

    builder.adjust(2)

    await callback.answer()
    await callback.message.edit_text(
        text="Select crypto from list:",
        reply_markup=builder.as_markup()
    )