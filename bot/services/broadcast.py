import asyncio
from dataclasses import dataclass
from time import time
from typing import Collection

from aiogram import Bot
from aiogram.exceptions import (
    TelegramBadRequest,
    TelegramForbiddenError,
    TelegramRetryAfter,
)


@dataclass(slots=True)
class BroadcastResult:
    total: int
    sent: int
    failed: int
    duration: float


async def broadcast_message(
    bot: Bot,
    from_chat_id: int,
    message_id: int,
    target_user_ids: Collection[int],
    delay: float = 0.04,
) -> BroadcastResult:
    """Barcha foydalanuvchilarga xavfsiz va limitlarga rioya qilgan holda xabar tarqatish."""
    total = len(target_user_ids)
    sent = 0
    failed = 0
    start_time = time()

    for uid in target_user_ids:
        try:
            await bot.copy_message(
                chat_id=uid,
                from_chat_id=from_chat_id,
                message_id=message_id,
            )
            sent += 1
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after)
            try:
                await bot.copy_message(
                    chat_id=uid,
                    from_chat_id=from_chat_id,
                    message_id=message_id,
                )
                sent += 1
            except Exception:
                failed += 1
        except (TelegramForbiddenError, TelegramBadRequest):
            failed += 1
        except Exception:
            failed += 1

        if delay > 0:
            await asyncio.sleep(delay)

    duration = time() - start_time
    return BroadcastResult(
        total=total, sent=sent, failed=failed, duration=duration
    )
