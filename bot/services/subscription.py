import logging

from aiogram import Bot
from aiogram.enums import ChatMemberStatus
from aiogram.exceptions import TelegramAPIError
from aiogram.types import User

from bot.db.models import Channel
from bot.db.repositories import Repository
from bot.keyboards.user import subscribe_kb
from bot.services import referral
from bot.texts import user as txt

log = logging.getLogger(__name__)


async def missing_channels(
    bot: Bot, repo: Repository, user_id: int
) -> list[Channel]:
    missing: list[Channel] = []
    for channel in await repo.channels():
        try:
            member = await bot.get_chat_member(channel.chat_id, user_id)
        except TelegramAPIError:
            log.exception("Cannot check channel %s", channel.chat_id)
            missing.append(channel)
            continue
        left = member.status in (ChatMemberStatus.LEFT, ChatMemberStatus.KICKED)
        if left or getattr(member, "is_member", True) is False:
            missing.append(channel)
    return missing


async def gate(bot: Bot, repo: Repository, user: User) -> bool:
    """Show the menu if subscribed, otherwise ask to subscribe."""
    if missing := await missing_channels(bot, repo, user.id):
        photo, text = await repo.get_subscribe_post()
        caption = text if text else txt.REQUIRE_SUBSCRIBE
        kb = subscribe_kb(missing)
        try:
            if photo:
                await bot.send_photo(
                    user.id,
                    photo=photo,
                    caption=caption,
                    reply_markup=kb,
                )
            else:
                await bot.send_message(
                    user.id,
                    caption,
                    reply_markup=kb,
                )
        except Exception:
            from bot.utils.emojis import strip_custom_emojis
            safe_caption = strip_custom_emojis(caption)
            if photo:
                await bot.send_photo(
                    user.id,
                    photo=photo,
                    caption=safe_caption,
                    reply_markup=kb,
                )
            else:
                await bot.send_message(
                    user.id,
                    safe_caption,
                    reply_markup=kb,
                )
        return False
    await referral.confirm(bot, repo, user.id)
    return True
