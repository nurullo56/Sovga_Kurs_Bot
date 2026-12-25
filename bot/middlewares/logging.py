import logging
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject

log = logging.getLogger(__name__)


class EventLoggingMiddleware(BaseMiddleware):
    """Kiruvchi xabarlar va callback_query'larni chiroyli loglovchi middleware."""

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        if isinstance(event, Message) and event.from_user:
            log.info(
                "Message [from: %s (%s)]: %s",
                event.from_user.id,
                event.from_user.full_name,
                event.text or event.caption or f"<{event.content_type}>",
            )
        elif isinstance(event, CallbackQuery) and event.from_user:
            log.info(
                "Callback [from: %s (%s)]: %s",
                event.from_user.id,
                event.from_user.full_name,
                event.data,
            )
        return await handler(event, data)
