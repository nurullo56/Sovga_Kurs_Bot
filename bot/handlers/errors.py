import logging

from aiogram import Router
from aiogram.types import ErrorEvent

log = logging.getLogger(__name__)

router = Router()


@router.error()
async def error_handler(event: ErrorEvent) -> None:
    log.exception(
        "Unhandled exception in update %s: %s",
        event.update.update_id if event.update else "unknown",
        event.exception,
    )
