from datetime import datetime
from html import escape
from urllib.parse import quote

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.utils.deep_linking import create_start_link

from bot.callbacks.user import UserActionCallback
from bot.config import TZ
from bot.db.repositories import Repository
from bot.keyboards.user import share_kb
from bot.services.subscription import gate
from bot.texts import user as txt

router = Router()


@router.callback_query(UserActionCallback.filter(F.action == "post"))
@router.callback_query(F.data == "post")
async def invite_post(call: CallbackQuery, bot: Bot, repo: Repository) -> None:
    await call.answer()
    if not await gate(bot, repo, call.from_user):
        return
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        await bot.send_message(call.from_user.id, txt.NO_ACTIVE_CAMPAIGN)
        return
    tiers = "\n".join(
        f"• {c.required_refs} ta taklif — {escape(c.title)}"
        for c in await repo.courses(campaign.id)
    )
    deadline = f"{datetime.fromtimestamp(campaign.ends_at, TZ):%d.%m %H:%M}"
    link = await create_start_link(bot, f"ref_{call.from_user.id}")
    share_url = (
        f"https://t.me/share/url?url={quote(link)}&text="
        f"{quote('🔥 Bepul kurslar aksiyasi boshlandi! Havola orqali kiring va kurslarga ega bo‘ling:')}"
    )
    full_copy = (
        f"🔥 Bepul kurslar aksiyasi!\n"
        f"Do‘stlaringizni taklif qiling va bepul kurslarni oching:\n\n"
        f"{tiers}\n\n"
        f"⏳ Muddat: {deadline} gacha\n\n"
        f"👉 Havola: {link}"
    )
    if len(full_copy) <= 256:
        copy_content = full_copy
    else:
        compact_copy = (
            f"🔥 Bepul kurslar aksiyasi boshlandi!\n"
            f"Havola orqali kiring va qimmatli kurslarni bepul qo‘lga kiriting:\n\n"
            f"👉 Havola: {link}"
        )
        copy_content = compact_copy if len(compact_copy) <= 256 else link[:256]
    invite_photo, invite_custom_caption = await repo.get_invite_post()
    welcome_photo, _ = await repo.get_welcome_post()
    target_photo = invite_photo if invite_photo else welcome_photo

    if invite_custom_caption:
        user_fn = escape(call.from_user.full_name or "Do‘stimiz")
        user_first = escape(call.from_user.first_name or "Do‘stimiz")
        try:
            content = invite_custom_caption.format(
                tiers=tiers,
                deadline=deadline,
                link=link,
                fullname=user_fn,
                name=user_first,
            )
        except Exception:
            content = (
                invite_custom_caption.replace("{tiers}", tiers)
                .replace("{deadline}", deadline)
                .replace("{link}", link)
                .replace("{fullname}", user_fn)
                .replace("{FullName}", user_fn)
                .replace("{name}", user_first)
                .replace("{Name}", user_first)
            )
    else:
        content = txt.invite_post_text(tiers, deadline, link)

    kb = share_kb(share_url, copy_content)
    try:
        if target_photo:
            if call.message.photo:
                await call.message.edit_media(
                    media=InputMediaPhoto(
                        media=target_photo, caption=content, parse_mode="HTML"
                    ),
                    reply_markup=kb,
                )
            else:
                await call.message.delete()
                await bot.send_photo(
                    call.from_user.id,
                    photo=target_photo,
                    caption=content,
                    reply_markup=kb,
                )
        else:
            if call.message.photo:
                await call.message.delete()
                await bot.send_message(call.from_user.id, content, reply_markup=kb)
            else:
                await call.message.edit_text(text=content, reply_markup=kb)
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e).lower():
            if target_photo:
                await bot.send_photo(
                    call.from_user.id,
                    photo=target_photo,
                    caption=content,
                    reply_markup=kb,
                )
            else:
                await bot.send_message(
                    call.from_user.id,
                    content,
                    reply_markup=kb,
                )
    except Exception:
        if target_photo:
            await bot.send_photo(
                call.from_user.id,
                photo=target_photo,
                caption=content,
                reply_markup=kb,
            )
        else:
            await bot.send_message(
                call.from_user.id,
                content,
                reply_markup=kb,
            )
