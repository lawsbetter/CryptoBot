from aiogram import Router, html
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.get_main_options import get_main_options_keyboard

router = Router()


@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer(
        f"Hello, {html.bold(message.from_user.full_name)}!",
        reply_markup=get_main_options_keyboard()
        )