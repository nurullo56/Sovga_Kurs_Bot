import asyncio
import logging
from html import escape
from time import time

from aiogram import Bot
from aiogram.exceptions import (
    TelegramBadRequest,
    TelegramForbiddenError,
    TelegramRetryAfter,
)

from bot.config import REMIND_BEFORE_DAYS
from bot.db.repositories import Repository
from bot.keyboards import post_kb
from bot.texts import user as txt

log = logging.getLogger(__name__)
INTERVAL = 600


async def send_reminders(bot: Bot, repo: Repository) -> None:
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        return
    left = campaign.ends_at - time()
    if left > REMIND_BEFORE_DAYS * 86400:
        return
    days = max(1, round(left / 86400))
    courses = {c.id: c for c in await repo.courses(campaign.id)}
    for user_id, invited, course_id, title in await repo.reminder_targets(
        campaign.id
    ):
        need = courses[course_id].required_refs - invited
        try:
            await bot.send_message(
                user_id,
                txt.REMINDER_MESSAGE.format(
                    days=days, invited=invited, need=need, title=escape(title)
                ),
                reply_markup=post_kb(),
            )
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after)
            continue  # retried on the next cycle
        except (TelegramForbiddenError, TelegramBadRequest):
            log.info("User %s is unreachable", user_id)
        await repo.mark_reminded(user_id, course_id)
        await asyncio.sleep(0.05)


async def send_inactivity_reminders(bot: Bot, repo: Repository) -> None:
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        return
    targets = await repo.inactivity_reminder_targets(
        campaign.id, inactivity_seconds=43200, cooldown_seconds=86400
    )
    for user_id, invited, course_id, title, need in targets:
        try:
            await bot.send_message(
                user_id,
                txt.INACTIVITY_REMINDER.format(
                    title=escape(title),
                    need=need,
                ),
                reply_markup=post_kb(),
            )
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after)
            continue
        except (TelegramForbiddenError, TelegramBadRequest):
            log.info("User %s is unreachable", user_id)
        await repo.mark_reminded(user_id, course_id)
        await asyncio.sleep(0.05)


async def run_scheduler(bot: Bot, repo: Repository) -> None:
    while True:
        try:
            await send_reminders(bot, repo)
            await send_inactivity_reminders(bot, repo)
        except Exception:
            log.exception("Reminder cycle failed")
        await asyncio.sleep(INTERVAL)
