import time
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject


class ThrottlingMiddleware(BaseMiddleware):
    """Foydalanuvchilar tomonidan yuborilgan ketma-ket tezkor so'rovlarni (spam) cheklovchi middleware."""

    def __init__(self, rate_limit: float = 0.5) -> None:
        self.rate_limit = rate_limit
        self.users: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        user_id: int | None = None
        if isinstance(event, Message) and event.from_user:
            user_id = event.from_user.id
        elif isinstance(event, CallbackQuery) and event.from_user:
            user_id = event.from_user.id

        if user_id:
            current_time = time.time()
            last_time = self.users.get(user_id, 0.0)

            if current_time - last_time < self.rate_limit:
                if isinstance(event, CallbackQuery):
                    await event.answer("Iltimos, biroz kuting! ⏳", show_alert=False)
                return None

            self.users[user_id] = current_time

            # Xotirani tozalash (1000 tadan oshganda eski yozuvlarni tozalash)
            if len(self.users) > 1000:
                expired_keys = [
                    uid for uid, t in self.users.items() if current_time - t > 10.0
                ]
                for uid in expired_keys:
                    self.users.pop(uid, None)

        return await handler(event, data)
