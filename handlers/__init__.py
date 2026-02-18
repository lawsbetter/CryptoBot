from aiogram import Router

from handlers.commands.command_start import router as start_router
from handlers.show_cryptos import router as show_cryptos_router
from handlers.crypto_handler import router as crypto_router

router = Router()

router.include_routers(
    start_router,
    show_cryptos_router,
    crypto_router
    )