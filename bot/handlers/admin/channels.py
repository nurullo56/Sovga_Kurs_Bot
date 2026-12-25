from html import escape

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, MessageOriginChannel

from bot.callbacks.admin import DeleteItemCallback
from bot.config import MAX_CHANNELS, MIN_CHANNELS
from bot.db.models import Channel
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_ADD_CHANNEL,
    BTN_CHANNEL_MGMT,
    BTN_DEL_CHANNEL,
    BTN_LIST_CHANNELS,
    cancel_reply_kb,
    channel_mgmt_reply_kb,
    channels_delete_kb,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt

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
