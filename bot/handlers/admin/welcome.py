from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InputMediaPhoto, Message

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
from bot.utils.emojis import strip_custom_emojis

router = Router()


async def send_page_preview(
    message_or_call: Message | CallbackQuery,
    repo: Repository,
    page: int = 1,
) -> None:
    """Tabriknoma yoki Taklif postini ko'rish va boshqarish tugmalarini chiqarish."""
    target = (
        message_or_call.message
        if isinstance(message_or_call, CallbackQuery)
        else message_or_call
    )
    kb = welcome_post_mgmt_kb(page=page)

    if page == 1:
        photo, text = await repo.get_welcome_post()
        caption = text if text else DEFAULT_WELCOME_POST
        full_caption = f"📄 <b>1-sahifa (Tabriknoma / Asosiy shartlar):</b>\n\n{caption}"
    else:
        photo, text = await repo.get_invite_post()
        caption = (
            text
            if text
            else "Standart taklif posti matni (foydalanuvchiga mos dinamik kurslar va referal havola bilan)"
        )
        full_caption = f"📄 <b>2-sahifa (Taklif posti):</b>\n\n{caption}"

    if isinstance(message_or_call, CallbackQuery) and message_or_call.message:
        try:
            if photo:
                await message_or_call.message.edit_media(
                    media=InputMediaPhoto(
                        media=photo, caption=full_caption, parse_mode="HTML"
                    ),
                    reply_markup=kb,
                )
                return
            else:
                await message_or_call.message.delete()
                await target.answer(full_caption, reply_markup=kb)
                return
        except Exception:
            pass

    if photo:
        await target.answer_photo(
            photo=photo,
            caption=full_caption,
            reply_markup=kb,
        )
    else:
        await target.answer(
            full_caption,
            reply_markup=kb,
        )


@router.message(F.text == BTN_WELCOME_POST)
async def welcome_post_mgmt(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    await state.clear()
    await send_page_preview(message, repo, page=1)


@router.callback_query(WelcomeActionCallback.filter(F.action == "view"))
async def view_page_callback(
    call: CallbackQuery,
    callback_data: WelcomeActionCallback,
    repo: Repository,
) -> None:
    await call.answer()
    await send_page_preview(call, repo, page=callback_data.page)


@router.callback_query(WelcomeActionCallback.filter(F.action == "edit"))
async def ask_edit_page(
    call: CallbackQuery,
    callback_data: WelcomeActionCallback,
    state: FSMContext,
) -> None:
    await call.answer()
    if callback_data.page == 1:
        await state.set_state(Form.welcome_post)
        await call.message.answer(
            txt.ASK_WELCOME_POST,
            reply_markup=cancel_reply_kb(),
        )
    else:
        await state.set_state(Form.invite_post)
        await call.message.answer(
            txt.ASK_INVITE_POST,
            reply_markup=cancel_reply_kb(),
        )


@router.callback_query(WelcomeActionCallback.filter(F.action == "reset"))
async def reset_page_handler(
    call: CallbackQuery,
    callback_data: WelcomeActionCallback,
    state: FSMContext,
    repo: Repository,
) -> None:
    await state.clear()
    if callback_data.page == 1:
        await repo.reset_welcome_post()
        await call.answer("1-sahifa standart holatga qaytarildi! 🔄", show_alert=True)
        await call.message.answer(txt.WELCOME_POST_RESET)
        await send_page_preview(call, repo, page=1)
    else:
        await repo.reset_invite_post()
        await call.answer("2-sahifa standart holatga qaytarildi! 🔄", show_alert=True)
        await call.message.answer(txt.INVITE_POST_RESET)
        await send_page_preview(call, repo, page=2)


@router.message(Form.welcome_post)
async def save_welcome_post_handler(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    current_photo, current_text = await repo.get_welcome_post()
    photo_file_id: str | None = current_photo
    caption: str = ""

    raw_html = message.html_text.strip()
    if message.photo:
        photo_file_id = message.photo[-1].file_id
        caption = raw_html or current_text or DEFAULT_WELCOME_POST
    elif message.text:
        caption = raw_html or current_text or DEFAULT_WELCOME_POST
    else:
        await message.answer("Iltimos, rasm yoki matn yuboring:")
        return

    if not caption:
        caption = current_text or DEFAULT_WELCOME_POST

    await repo.save_welcome_post(photo_file_id, caption)
    await state.clear()
    await message.answer(
        txt.WELCOME_POST_UPDATED,
        reply_markup=admin_reply_kb(),
    )
    try:
        await send_page_preview(message, repo, page=1)
    except Exception:
        pass


@router.message(Form.invite_post)
async def save_invite_post_handler(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    current_photo, current_text = await repo.get_invite_post()
    photo_file_id: str | None = current_photo
    caption: str | None = None

    raw_html = message.html_text.strip()
    if message.photo:
        photo_file_id = message.photo[-1].file_id
        if message.caption:
            caption = raw_html
        else:
            caption = current_text
    elif message.text:
        caption = raw_html
    else:
        await message.answer("Iltimos, rasm yoki matn yuboring:")
        return

    await repo.save_invite_post(photo_file_id, caption)
    await state.clear()
    await message.answer(
        txt.INVITE_POST_UPDATED,
        reply_markup=admin_reply_kb(),
    )
    try:
        await send_page_preview(message, repo, page=2)
    except Exception:
        pass
