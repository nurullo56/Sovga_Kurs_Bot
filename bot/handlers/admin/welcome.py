from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.callbacks.admin import WelcomeActionCallback
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_WELCOME_POST,
    admin_reply_kb,
    cancel_reply_kb,
    welcome_post_mgmt_kb,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt
from bot.texts.user import DEFAULT_WELCOME_POST

router = Router()


async def send_welcome_preview(
    message_or_call: Message | CallbackQuery,
    photo_file_id: str | None,
    caption: str,
) -> None:
    """Tabriknoma postini ko'rish va boshqarish tugmalarini chiqarish."""
    target = (
        message_or_call.message
        if isinstance(message_or_call, CallbackQuery)
        else message_or_call
    )
    kb = welcome_post_mgmt_kb()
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


@router.message(F.text == BTN_WELCOME_POST)
async def welcome_post_mgmt(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    await state.clear()
    photo, text = await repo.get_welcome_post()
    caption = text if text else DEFAULT_WELCOME_POST
    await send_welcome_preview(message, photo, caption)


@router.callback_query(WelcomeActionCallback.filter(F.action == "edit"))
async def ask_new_welcome_post(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer()
    await state.set_state(Form.welcome_post)
    await call.message.answer(
        txt.ASK_WELCOME_POST,
        reply_markup=cancel_reply_kb(),
    )


@router.callback_query(WelcomeActionCallback.filter(F.action == "reset"))
async def reset_welcome_post_handler(
    call: CallbackQuery, state: FSMContext, repo: Repository
) -> None:
    await state.clear()
    await repo.reset_welcome_post()
    await call.answer("Standart holatga qaytarildi! 🔄", show_alert=True)
    await call.message.answer(txt.WELCOME_POST_RESET)
    await send_welcome_preview(call.message, None, DEFAULT_WELCOME_POST)


@router.message(Form.welcome_post)
async def save_welcome_post_handler(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    current_photo, current_text = await repo.get_welcome_post()
    photo_file_id: str | None = current_photo
    caption: str = ""

    if message.photo:
        photo_file_id = message.photo[-1].file_id
        caption = message.caption or current_text or DEFAULT_WELCOME_POST
    elif message.text:
        caption = message.text.strip()
    else:
        await message.answer(
            "Iltimos, rasm yoki matn yuboring:"
        )
        return

    if not caption:
        caption = current_text or DEFAULT_WELCOME_POST

    await repo.save_welcome_post(photo_file_id, caption)
    await state.clear()
    await message.answer(
        txt.WELCOME_POST_UPDATED,
        reply_markup=admin_reply_kb(),
    )
    await send_welcome_preview(message, photo_file_id, caption)
