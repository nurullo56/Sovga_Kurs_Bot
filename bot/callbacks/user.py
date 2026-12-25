from aiogram.filters.callback_data import CallbackData


class UserActionCallback(CallbackData, prefix="usr"):
    action: str  # "check", "post", "my"
