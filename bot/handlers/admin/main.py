from datetime import datetime, timedelta

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InputMediaPhoto, Message

from bot.config import TZ, Config
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_BACK,
    BTN_CAMPAIGN,
    BTN_CANCEL,
    BTN_STATISTICS,
    admin_reply_kb,
    cancel_reply_kb,
    statistics_options_kb,
)
from bot.services.charts import generate_statistics_infographic
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt

router = Router()


@router.message(Command("admin"))
@router.message(F.text == BTN_BACK)
async def main_panel(message: Message, state: FSMContext) -> None:
    await state.clear()
    user_mention = message.from_user.mention_html()
    greeting = txt.get_random_admin_greeting(user_mention)
    await message.answer(greeting, reply_markup=admin_reply_kb())


@router.message(Command("cancel"))
@router.message(F.text == BTN_CANCEL)
async def cancel_handler(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(txt.CANCELLED, reply_markup=admin_reply_kb())


async def _build_statistics_payload(repo: Repository, config: Config):
    conv_statistics = await repo.get_conversion_statistics()
    daily_growth = await repo.get_daily_growth(days=7)
    course_statistics = await repo.get_course_statistics()

    photo = generate_statistics_infographic(
        total_users=int(conv_statistics["total_users"]),
        confirmed_refs=int(conv_statistics["confirmed_refs"]),
        total_grants=int(conv_statistics["total_grants"]),
        conversion_rate=float(conv_statistics["conversion_rate"]),
        daily_growth=daily_growth,
        course_statistics=course_statistics,
    )

    caption = txt.STATISTICS_TITLE.format(
        users=conv_statistics["total_users"],
        refs=conv_statistics["confirmed_refs"],
        grants=conv_statistics["total_grants"],
        conv=conv_statistics["conversion_rate"],
    )
    kb = statistics_options_kb(config.mini_app_url)
    return photo, caption, kb


@router.message(F.text == BTN_STATISTICS)
async def show_statistics(
    message: Message, repo: Repository, config: Config
) -> None:
    photo, caption, kb = await _build_statistics_payload(repo, config)
    await message.answer_photo(
        photo=photo,
        caption=caption,
        reply_markup=kb,
    )


@router.callback_query(F.data == "admin_refresh_statistics")
async def refresh_statistics_callback(
    callback: CallbackQuery, repo: Repository, config: Config
) -> None:
    photo, caption, kb = await _build_statistics_payload(repo, config)
    try:
        await callback.message.edit_media(
            media=InputMediaPhoto(media=photo, caption=caption),
            reply_markup=kb,
        )
        await callback.answer("✅ Statistika yangilandi!")
    except Exception:
        await callback.answer("Statistika allaqachon eng so‘nggi holatda.")


@router.message(F.text == BTN_CAMPAIGN)
async def ask_campaign(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.campaign)
    await message.answer(txt.ASK_CAMPAIGN, reply_markup=cancel_reply_kb())


@router.message(Form.campaign, F.text)
async def set_campaign(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    try:
        date, clock, days = message.text.split()
        start = datetime.strptime(f"{date} {clock}", "%d.%m.%Y %H:%M").replace(
            tzinfo=TZ
        )
        end = start + timedelta(days=int(days))
        if end <= max(start, datetime.now(TZ)):
            raise ValueError
    except (ValueError, OverflowError):
        await message.answer(txt.CAMPAIGN_ERROR)
        return
    await repo.save_campaign(int(start.timestamp()), int(end.timestamp()))
    await state.clear()
    await message.answer(
        txt.CAMPAIGN_SUCCESS.format(end=end), reply_markup=admin_reply_kb()
    )


def contains_custom_emoji(message: Message) -> bool:
    return any(e.type == "custom_emoji" for e in (message.entities or []))


@router.message(F.text.startswith("/getemoji"), contains_custom_emoji)
async def inspect_custom_emojis(message: Message, state: FSMContext) -> None:
    """Admin botga custom emoji yuborganida uning ID si va HTML kodini chiqarib beradi."""
    current_state = await state.get_state()
    if current_state:
        return

    custom_emojis = [
        e for e in (message.entities or []) if e.type == "custom_emoji"
    ]
    if not custom_emojis:
        return

    lines = ["✨ <b>Telegram Premium Custom Emoji aniqlandi!</b>\n"]
    for idx, e in enumerate(custom_emojis, 1):
        emoji_char = e.extract_from(message.text) if message.text else "✨"
        lines.append(
            f"<b>{idx}. Ko‘rinishi:</b> <tg-emoji emoji-id=\"{e.custom_emoji_id}\">{emoji_char}</tg-emoji>\n"
            f"🆔 <b>Emoji ID:</b> <code>{e.custom_emoji_id}</code>\n\n"
            f"💬 <b>Xabarlarda ishlatish:</b>\n"
            f"<code>&lt;tg-emoji emoji-id=\"{e.custom_emoji_id}\"&gt;{emoji_char}&lt;/tg-emoji&gt;</code>\n\n"
            f"🔘 <b>Inline tugmalarda ishlatish:</b>\n"
            f"<code>icon_custom_emoji_id=\"{e.custom_emoji_id}\"</code>\n"
        )

    lines.append(
        "<i>💡 Maxsus emojilaringiz to‘plamini yaratib, ularni botga yuborsangiz, har birining ID raqamini bir zumda bilib olasiz!</i>"
    )
    await message.reply("\n".join(lines))
