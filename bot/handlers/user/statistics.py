from html import escape

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery

from bot.callbacks.user import UserActionCallback
from bot.db.repositories import Repository
from bot.keyboards.user import next_goal_kb
from bot.services import rewards
from bot.services.subscription import gate
from bot.texts import user as txt
from bot.utils.emojis import strip_custom_emojis, tg_emoji

router = Router()


@router.callback_query(UserActionCallback.filter(F.action == "my"))
@router.callback_query(F.data == "my")
async def my_statistics(call: CallbackQuery, bot: Bot, repo: Repository) -> None:
    await call.answer()
    user_id = call.from_user.id
    if not await gate(bot, repo, call.from_user):
        return
    await rewards.grant_available(bot, repo, user_id)
    campaign = await repo.current_campaign()
    if not campaign or not campaign.is_running:
        await bot.send_message(user_id, txt.NO_ACTIVE_CAMPAIGN)
        return

    invited = await repo.count_referrals(user_id, campaign.id)
    all_courses = await repo.courses(campaign.id)
    granted = await repo.granted_courses(user_id)
    granted_ids = {c.id for c in granted}

    chart_ico = tg_emoji("chart", "📊")
    users_ico = tg_emoji("users", "👥")
    book_ico = tg_emoji("book", "📚")
    check_ico = tg_emoji("check", "✅")
    gift_ico = tg_emoji("gift", "🎁")
    lock_ico = tg_emoji("lock", "🔒")
    lightning_ico = tg_emoji("lightning", "⚡")
    trophy_ico = tg_emoji("trophy", "🏆")

    lines = [
        f"{chart_ico} <b>Sizning natijangiz:</b>\n"
        f"{users_ico} Jami takliflaringiz: <b>{invited} ta</b>\n",
        f"{book_ico} <b>Kurslar holati:</b>",
    ]
    nearest_locked = None
    for idx, c in enumerate(all_courses, 1):
        if c.id in granted_ids:
            lines.append(
                f"{check_ico} {idx}. {escape(c.title)} ({c.required_refs} ta) — <b>OCHILGAN</b> {gift_ico}"
            )
        else:
            need = c.required_refs - invited
            lines.append(
                f"{lock_ico} {idx}. {escape(c.title)} ({c.required_refs} ta) — Yana {need} ta qoldi!"
            )
            if nearest_locked is None:
                nearest_locked = (c, need)

    if nearest_locked:
        c, need = nearest_locked
        bar = txt.render_progress_bar(invited, c.required_refs)
        lines.append(f"\n{lightning_ico} <b>{escape(c.title)}</b> gacha progress:\n{bar}")
        lines.append(
            f"\nKeyingi kursni ochish uchun yana <b>{need} ta</b> do‘stingizni taklif qiling! 👇"
        )
    elif all_courses:
        lines.append(
            f"\n{trophy_ico} <b>Tabriklaymiz! Barcha mavjud kurslarni ochib bo‘ldingiz!</b>"
        )

    statistics_content = "\n".join(lines)
    kb = next_goal_kb()
    try:
        if call.message.photo:
            await call.message.edit_caption(
                caption=statistics_content, reply_markup=kb
            )
        else:
            await call.message.edit_text(text=statistics_content, reply_markup=kb)
    except TelegramBadRequest as e:
        err_str = str(e).lower()
        if "document_invalid" in err_str:
            clean_content = strip_custom_emojis(statistics_content)
            try:
                if call.message.photo:
                    await call.message.edit_caption(caption=clean_content, reply_markup=kb)
                else:
                    await call.message.edit_text(text=clean_content, reply_markup=kb)
            except Exception:
                await bot.send_message(user_id, clean_content, reply_markup=kb)
        elif "message is not modified" not in err_str:
            await bot.send_message(
                user_id,
                statistics_content,
                reply_markup=kb,
            )
    except Exception:
        await bot.send_message(
            user_id,
            statistics_content,
            reply_markup=kb,
        )

    course_rank = {c.id: idx for idx, c in enumerate(all_courses)}
    for course in granted:
        c_idx = course_rank.get(course.id, 0)
        await rewards.send_course(bot, user_id, course, course_idx=c_idx)
