from aiogram import Router

from .command_start import router as start_router

router = Router()

router.include_routers(
    start_router
    )