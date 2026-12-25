from datetime import datetime, timedelta

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.config import TZ
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_BACK,
    BTN_CAMPAIGN,
    BTN_CANCEL,
    BTN_STATS,
    admin_reply_kb,
    cancel_reply_kb,
)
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


@router.message(F.text == BTN_STATS)
async def show_stats(message: Message, repo: Repository) -> None:
    users, refs, grants = await repo.get_stats()
    await message.answer(
        txt.STATS_TITLE.format(users=users, refs=refs, grants=grants),
        reply_markup=admin_reply_kb(),
    )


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
