import asyncio
import html
from dataclasses import dataclass
from time import time
from typing import Collection

from aiogram import Bot
from aiogram.exceptions import (
    TelegramBadRequest,
    TelegramForbiddenError,
    TelegramRetryAfter,
)
from aiogram.types import InlineKeyboardMarkup

from bot.utils.emojis import strip_custom_emojis


@dataclass(slots=True)
class BroadcastResult:
    total: int
    sent: int
    failed: int
    duration: float


def personalize_html(template_html: str, full_name: str) -> str:
    """Xabar matnidagi {fullname} yoki {name} teglarini foydalanuvchining ismiga moslab xavfsiz almashtiradi."""
    raw_name = full_name.strip() if full_name else "Do‘stimiz"
    safe_fullname = html.escape(raw_name)
    safe_firstname = html.escape(raw_name.split()[0])

    res = template_html
    for placeholder in (
        "{fullname}",
        "{FullName}",
        "{FULLNAME}",
        "{Fullname}",
        "{full_name}",
    ):
        res = res.replace(placeholder, safe_fullname)
    for placeholder in (
        "{name}",
        "{Name}",
        "{NAME}",
        "{first_name}",
        "{firstname}",
    ):
        res = res.replace(placeholder, safe_firstname)
    return res


async def broadcast_message(
    bot: Bot,
    from_chat_id: int,
    message_id: int,
    target_user_ids: Collection[int],
    delay: float = 0.04,
) -> BroadcastResult:
    """Oddiy rejim: Barcha foydalanuvchilarga xabarni aslidagidek nusxalab (copy_message) tarqatish."""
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


async def broadcast_personalized_message(
    bot: Bot,
    target_users: Collection[tuple[int, str]],
    template_html: str,
    photo_file_id: str | None = None,
    video_file_id: str | None = None,
    animation_file_id: str | None = None,
    reply_markup: InlineKeyboardMarkup | None = None,
    delay: float = 0.04,
) -> BroadcastResult:
    """
    Shaxsiylashtirilgan rejim: Har bir foydalanuvchining ismini {fullname} o'rniga qo'ygan holda,
    Custom Emojilarni to'liq saqlab (HTML formatda) tarqatish.
    """
    total = len(target_users)
    sent = 0
    failed = 0
    start_time = time()

    for uid, full_name in target_users:
        personalized_text = personalize_html(template_html, full_name)

        async def _deliver(text: str) -> None:
            if photo_file_id:
                await bot.send_photo(
                    chat_id=uid,
                    photo=photo_file_id,
                    caption=text,
                    parse_mode="HTML",
                    reply_markup=reply_markup,
                )
            elif video_file_id:
                await bot.send_video(
                    chat_id=uid,
                    video=video_file_id,
                    caption=text,
                    parse_mode="HTML",
                    reply_markup=reply_markup,
                )
            elif animation_file_id:
                await bot.send_animation(
                    chat_id=uid,
                    animation=animation_file_id,
                    caption=text,
                    parse_mode="HTML",
                    reply_markup=reply_markup,
                )
            else:
                await bot.send_message(
                    chat_id=uid,
                    text=text,
                    parse_mode="HTML",
                    reply_markup=reply_markup,
                )

        try:
            await _deliver(personalized_text)
            sent += 1
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after)
            try:
                await _deliver(personalized_text)
                sent += 1
            except Exception:
                failed += 1
        except TelegramBadRequest as e:
            if "DOCUMENT_INVALID" in str(e):
                safe_text = strip_custom_emojis(personalized_text)
                try:
                    await _deliver(safe_text)
                    sent += 1
                except Exception:
                    failed += 1
            else:
                failed += 1
        except TelegramForbiddenError:
            failed += 1
        except Exception:
            failed += 1

        if delay > 0:
            await asyncio.sleep(delay)

    duration = time() - start_time
    return BroadcastResult(
        total=total, sent=sent, failed=failed, duration=duration
    )
