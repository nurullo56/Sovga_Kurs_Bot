from html import escape

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, MessageOriginChannel

from bot.callbacks.admin import DeleteItemCallback, SubscribeMsgCallback
from bot.config import MAX_CHANNELS, MIN_CHANNELS
from bot.db.models import Channel
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_ADD_CHANNEL,
    BTN_CHANNEL_MGMT,
    BTN_DEL_CHANNEL,
    BTN_LIST_CHANNELS,
    BTN_SUBSCRIBE_MSG,
    cancel_reply_kb,
    channel_mgmt_reply_kb,
    channels_delete_kb,
    subscribe_msg_mgmt_kb,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt
from bot.texts.user import REQUIRE_SUBSCRIBE
from bot.utils.emojis import strip_custom_emojis

router = Router()


@router.message(F.text == BTN_CHANNEL_MGMT)
async def channel_mgmt(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        txt.CHANNEL_MGMT_TITLE, reply_markup=channel_mgmt_reply_kb()
    )


@router.message(F.text == BTN_ADD_CHANNEL)
async def ask_channel(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    if len(await repo.channels()) >= MAX_CHANNELS:
        await message.answer(
            txt.CHANNEL_LIMIT.format(max_channels=MAX_CHANNELS)
        )
        return
    await state.set_state(Form.channel)
    await message.answer(txt.ASK_CHANNEL, reply_markup=cancel_reply_kb())


@router.message(Form.channel, F.forward_origin)
async def add_channel(
    message: Message, state: FSMContext, bot: Bot, repo: Repository
) -> None:
    origin = message.forward_origin
    if not isinstance(origin, MessageOriginChannel):
        await message.answer(txt.FORWARD_FROM_CHANNEL)
        return
    try:
        link = await bot.create_chat_invite_link(origin.chat.id)
    except TelegramAPIError:
        await message.answer(txt.NOT_CHANNEL_ADMIN)
        return
    await repo.add_channel(
        Channel(origin.chat.id, origin.chat.title, link.invite_link)
    )
    await state.clear()
    total = len(await repo.channels())
    note = f" (kamida {MIN_CHANNELS} ta kerak)" * (total < MIN_CHANNELS)
    await message.answer(
        txt.CHANNEL_SUCCESS.format(total=total, note=note),
        reply_markup=channel_mgmt_reply_kb(),
    )


@router.message(F.text == BTN_DEL_CHANNEL)
async def del_channel_prompt(message: Message, repo: Repository) -> None:
    channels = await repo.channels()
    if not channels:
        await message.answer(txt.NO_CHANNELS)
        return
    await message.answer(
        txt.DELETE_CHANNEL_PROMPT,
        reply_markup=channels_delete_kb(channels),
    )


@router.message(F.text == BTN_LIST_CHANNELS)
async def list_channels(message: Message, repo: Repository) -> None:
    channels = await repo.channels()
    if not channels:
        await message.answer(txt.NO_CHANNELS)
        return
    items = "\n".join(
        f"{i}. <a href='{c.invite_link}'>{escape(c.title)}</a>"
        for i, c in enumerate(channels, 1)
    )
    await message.answer(
        txt.CHANNELS_LIST_HEADER.format(total=len(channels), items=items),
        disable_web_page_preview=True,
    )


@router.callback_query(DeleteItemCallback.filter(F.kind == "ch"))
async def delete_channel(
    call: CallbackQuery, callback_data: DeleteItemCallback, repo: Repository
) -> None:
    await repo.delete_channel(callback_data.item_id)
    await call.answer("Kanal o‘chirildi! ✅", show_alert=True)
    channels = await repo.channels()
    if not channels:
        await call.message.edit_text(txt.NO_CHANNELS)
        return
    await call.message.edit_text(
        txt.DELETE_CHANNEL_PROMPT,
        reply_markup=channels_delete_kb(channels),
    )


# ================= OBUNA XABARINI SOZLASH =================
async def send_subscribe_preview(
    message_or_call: Message | CallbackQuery,
    photo_file_id: str | None,
    caption: str,
) -> None:
    target = (
        message_or_call.message
        if isinstance(message_or_call, CallbackQuery)
        else message_or_call
    )
    kb = subscribe_msg_mgmt_kb()
    try:
        if photo_file_id:
            await target.answer_photo(
                photo=photo_file_id,
                caption=caption,
                reply_markup=kb,
            )
        else:
            await target.answer(
                caption,
                reply_markup=kb,
            )
    except Exception:
        # Agar qandaydir maxsus emoji ID Telegramda xatolik bersa, xavfsiz tozalangan shaklda yuboramiz
        safe_caption = strip_custom_emojis(caption)
        if photo_file_id:
            await target.answer_photo(
                photo=photo_file_id,
                caption=safe_caption,
                reply_markup=kb,
            )
        else:
            await target.answer(
                safe_caption,
                reply_markup=kb,
            )


@router.message(F.text == BTN_SUBSCRIBE_MSG)
async def subscribe_msg_mgmt(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    await state.clear()
    photo, text = await repo.get_subscribe_post()
    caption = text if text else REQUIRE_SUBSCRIBE
    await send_subscribe_preview(message, photo, caption)


@router.callback_query(SubscribeMsgCallback.filter(F.action == "edit"))
async def ask_new_subscribe_msg(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer()
    await state.set_state(Form.subscribe_post)
    await call.message.answer(
        txt.ASK_SUBSCRIBE_MSG,
        reply_markup=cancel_reply_kb(),
    )


@router.callback_query(SubscribeMsgCallback.filter(F.action == "reset"))
async def reset_subscribe_msg_handler(
    call: CallbackQuery, state: FSMContext, repo: Repository
) -> None:
    await state.clear()
    await repo.reset_subscribe_post()
    await call.answer("Standart holatga qaytarildi! 🔄", show_alert=True)
    await call.message.answer(txt.SUBSCRIBE_MSG_RESET)
    await send_subscribe_preview(call.message, None, REQUIRE_SUBSCRIBE)


@router.message(Form.subscribe_post)
async def save_subscribe_msg_handler(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    current_photo, current_text = await repo.get_subscribe_post()
    photo_file_id: str | None = current_photo
    caption: str = ""

    raw_html = message.html_text.strip()
    if message.photo:
        photo_file_id = message.photo[-1].file_id
        caption = raw_html or current_text or REQUIRE_SUBSCRIBE
    elif message.text:
        caption = raw_html or current_text or REQUIRE_SUBSCRIBE
    else:
        await message.answer(
            "Iltimos, rasm yoki matn yuboring:"
        )
        return

    if not caption:
        caption = current_text or REQUIRE_SUBSCRIBE

    await repo.save_subscribe_post(photo_file_id, caption)
    await state.clear()
    await message.answer(
        txt.SUBSCRIBE_MSG_UPDATED,
        reply_markup=channel_mgmt_reply_kb(),
    )
    try:
        await send_subscribe_preview(message, photo_file_id, caption)
    except Exception:
        pass
