import logging
from html import escape

from aiogram import Bot, Router
from aiogram.enums import ChatMemberStatus
from aiogram.types import ChatMemberUpdated

from bot.db.repositories import Repository
from bot.services.rewards import grant_available
from bot.texts import user as txt

log = logging.getLogger(__name__)

router = Router()

MEMBER_STATUSES = {
    ChatMemberStatus.MEMBER,
    ChatMemberStatus.ADMINISTRATOR,
    ChatMemberStatus.CREATOR,
    ChatMemberStatus.RESTRICTED,
}

LEFT_STATUSES = {
    ChatMemberStatus.LEFT,
    ChatMemberStatus.KICKED,
}


@router.chat_member()
async def on_chat_member_updated(
    event: ChatMemberUpdated, bot: Bot, repo: Repository
) -> None:
    """Homiy kanallardagi a'zolar kirish/chiqishini nazorat qilish."""
    chat_id = event.chat.id

    # Faqat majburiy homiy kanallarni tekshirish
    if not await repo.is_required_channel(chat_id):
        return

    old_status = event.old_chat_member.status
    new_status = event.new_chat_member.status
    user = event.new_chat_member.user

    # 1. KANALDAN CHIQIB KETISH (UNSUBSCRIBE) HODISASI
    if old_status in MEMBER_STATUSES and new_status in LEFT_STATUSES:
        deactivated = await repo.deactivate_referral(user.id)
        if deactivated:
            referrer_id, campaign_id = deactivated
            active_refs = await repo.count_referrals(referrer_id, campaign_id)

            invitee_user = await repo.get_user(user.id)
            invitee_name = invitee_user[1] if invitee_user else user.full_name
            invitee_link = f"<a href='tg://user?id={user.id}'>{escape(invitee_name)}</a>"

            alert_text = txt.REFERRAL_UNSUBSCRIBED_ALERT.format(
                invitee=invitee_link,
                invited=active_refs,
            )

            try:
                await bot.send_message(referrer_id, alert_text, parse_mode="HTML")
                log.info(
                    "Foydalanuvchi %s kanaldan chiqdi. Referrer %s faol referallari: %s",
                    user.id,
                    referrer_id,
                    active_refs,
                )
            except Exception as e:
                log.warning("Referrer %s ga xabar yuborilmadi: %s", referrer_id, e)

    # 2. KANALGA QAYTA A'ZO BO'LISH (RE-SUBSCRIBE) HODISASI
    elif old_status in LEFT_STATUSES and new_status in MEMBER_STATUSES:
        reactivated = await repo.reactivate_referral(user.id)
        if reactivated:
            referrer_id, campaign_id = reactivated
            active_refs = await repo.count_referrals(referrer_id, campaign_id)

            invitee_user = await repo.get_user(user.id)
            invitee_name = invitee_user[1] if invitee_user else user.full_name
            invitee_link = f"<a href='tg://user?id={user.id}'>{escape(invitee_name)}</a>"

            alert_text = txt.REFERRAL_RESUBSCRIBED_ALERT.format(
                invitee=invitee_link,
                invited=active_refs,
            )

            try:
                await bot.send_message(referrer_id, alert_text, parse_mode="HTML")
                log.info(
                    "Foydalanuvchi %s kanalga qaytdi. Referrer %s faol referallari tiklandi: %s",
                    user.id,
                    referrer_id,
                    active_refs,
                )
            except Exception as e:
                log.warning("Referrer %s ga xabar yuborilmadi: %s", referrer_id, e)

            # Kurs ochish ehtimolini qayta tekshirish
            await grant_available(bot, repo, referrer_id)
