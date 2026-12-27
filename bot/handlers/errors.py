import logging

from aiogram import Router
from aiogram.exceptions import TelegramNetworkError
from aiogram.types import ErrorEvent

log = logging.getLogger(__name__)

router = Router()


@router.error()
async def error_handler(event: ErrorEvent) -> None:
    if isinstance(event.exception, TelegramNetworkError):
        log.warning(
            "⚠️ Vaqtincha internet/tarmoq uzilishi yuz berdi (TelegramNetworkError): %s",
            event.exception,
        )
        return

    log.exception(
        "Unhandled exception in update %s: %s",
        event.update.update_id if event.update else "unknown",
        event.exception,
    )