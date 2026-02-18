from aiogram.filters.callback_data import CallbackData

class CryptoClick(CallbackData, prefix="coin"):
    name: str

class CurrencyClick(CallbackData, prefix="currency"):
    name: str