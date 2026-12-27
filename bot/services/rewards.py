import logging
from html import escape

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError, TelegramBadRequest

from bot.db.repositories import Course, Repository
from bot.keyboards import link_kb, next_goal_kb
from bot.texts import user as txt
from bot.utils.emojis import strip_custom_emojis, tg_emoji

log = logging.getLogger(__name__)


async def send_course(
    bot: Bot, user_id: int, course: Course, course_idx: int = 0
) -> None:
    """Delivery lives here only: change this to move off Telegram channels."""
    try:
        link = await bot.create_chat_invite_link(
            course.chat_id, creates_join_request=True
        )
        msg_text, btn_text, emoji_name = txt.get_course_unlock_payload(
            escape(course.title), course_idx
        )
        try:
            await bot.send_message(
                user_id,
                msg_text,
                reply_markup=link_kb(
                    btn_text, link.invite_link, emoji_name=emoji_name
                ),
            )
        except TelegramBadRequest as e:
            if "DOCUMENT_INVALID" in str(e):
                from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

                await bot.send_message(
                    user_id,
                    strip_custom_emojis(msg_text),
                    reply_markup=InlineKeyboardMarkup(
                        inline_keyboard=[
                            [
                                InlineKeyboardButton(
                                    text=btn_text, url=link.invite_link
                                )
                            ]
                        ]
                    ),
                )
            else:
                raise
    except TelegramAPIError:
        log.exception("Course %s not sent to %s", course.id, user_id)


async def grant_available(bot: Bot, repo: Repository, user_id: int) -> None:
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        return
    invited = await repo.count_referrals(user_id, campaign.id)
    courses = await repo.courses(campaign.id)
    course_rank = {c.id: idx for idx, c in enumerate(courses)}
    newly_granted: list[Course] = []
    for course in courses:
        if course.required_refs <= invited and await repo.grant(
            user_id, course.id
        ):
            c_idx = course_rank.get(course.id, 0)
            await send_course(bot, user_id, course, course_idx=c_idx)
            newly_granted.append(course)

    if newly_granted:
        next_course = next((c for c in courses if c.required_refs > invited), None)
        if next_course:
            need = next_course.required_refs - invited
            try:
                await bot.send_message(
                    user_id,
                    txt.NEXT_COURSE_MOTIVATION.format(
                        next_title=escape(next_course.title),
                        need=need,
                    ),
                    reply_markup=next_goal_kb(),
                )
            except TelegramAPIError:
                log.warning("Could not send next goal motivation to %s", user_id)
        else:
            try:
                await bot.send_message(
                    user_id,
                    txt.ALL_COURSES_UNLOCKED,
                )
            except TelegramAPIError:
                pass
