import logging

from html import escape

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError

from bot.db.repositories import Repository
from bot.services.rewards import grant_available
from bot.texts import user as txt

log = logging.getLogger(__name__)


async def register(
    repo: Repository, user_id: int, name: str, payload: str | None
) -> None:
    is_new = await repo.add_user(user_id, name)
    if not (is_new and payload and payload.startswith("ref_")):
        return
    referrer = payload.removeprefix("ref_")
    campaign = await repo.current_campaign()
    if referrer.isdecimal() and campaign and campaign.is_running:
        await repo.add_referral(user_id, int(referrer), campaign.id)


async def confirm(bot: Bot, repo: Repository, invitee_id: int) -> None:
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        return
    referrer = await repo.confirm_referral(invitee_id, campaign.id)
    if referrer is None:
        return

    # Qo'shilgan do'stning ismini olish va profiliga havola qilish
    invitee_user = await repo.get_user(invitee_id)
    invitee_name = invitee_user[1] if invitee_user else "Do‘stingiz"
    invitee_link = f"<a href='tg://user?id={invitee_id}'>{escape(invitee_name)}</a>"

    invited = await repo.count_referrals(referrer, campaign.id)
    text = txt.REFERRAL_CONFIRMED.format(
        invitee=invitee_link,
        invited=invited,
    )
    nearest = next((c for c in await repo.courses(campaign.id)
                    if c.required_refs > invited), None)
    if nearest:
        text += txt.REFERRAL_NEXT_GOAL.format(
            need=nearest.required_refs - invited
        )
    try:
        await bot.send_message(referrer, text, parse_mode="HTML")
    except TelegramAPIError:
        log.warning("Referrer %s is unreachable", referrer)
    await grant_available(bot, repo, referrer)
