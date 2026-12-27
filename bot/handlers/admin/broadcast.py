from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.callbacks.admin import BroadcastCallback
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_BROADCAST,
    admin_reply_kb,
    broadcast_confirm_kb,
    broadcast_final_confirm_kb,
    cancel_reply_kb,
)
from bot.services.broadcast import (
    broadcast_message,
    broadcast_personalized_message,
    personalize_html,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt
from bot.utils.emojis import strip_custom_emojis

router = Router()


@router.message(F.text == BTN_BROADCAST)
async def ask_broadcast_msg(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    user_ids = await repo.get_all_user_ids()
    if not user_ids:
        await message.answer(txt.NO_USERS_FOR_BROADCAST)
        return
    await state.set_state(Form.broadcast_message)
    await message.answer(
        txt.ASK_BROADCAST_MESSAGE, reply_markup=cancel_reply_kb()
    )


@router.message(Form.broadcast_message)
async def preview_broadcast(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    user_ids = await repo.get_all_user_ids()

    text_html = ""
    if message.text or message.caption:
        text_html = message.html_text.strip()

    photo_id = message.photo[-1].file_id if message.photo else None
    video_id = message.video.file_id if message.video else None
    animation_id = message.animation.file_id if message.animation else None

    await state.update_data(
        broadcast_chat_id=message.chat.id,
        broadcast_message_id=message.message_id,
        broadcast_text_html=text_html,
        broadcast_photo_id=photo_id,
        broadcast_video_id=video_id,
        broadcast_animation_id=animation_id,
    )

    # 1. Admin uchun asil nusxa ko'rinishi
    await message.send_copy(chat_id=message.chat.id)

    # 2. Agar {fullname} yoki {name} ishlatilgan bo'lsa, adminning o'z ismi bilan namunani ko'rsatamiz
    lower_text = text_html.lower()
    if "{fullname}" in lower_text or "{name}" in lower_text:
        sample_preview = personalize_html(text_html, message.from_user.full_name)
        try:
            await message.answer(
                f"👤 <b>«{message.from_user.full_name}» uchun namunaviy ko‘rinish:</b>\n\n{sample_preview}"
            )
        except Exception:
            safe_preview = strip_custom_emojis(sample_preview)
            await message.answer(
                f"👤 <b>«{message.from_user.full_name}» uchun namunaviy ko‘rinish:</b>\n\n{safe_preview}"
            )

    # 3. Yuborish usulini tanlash tugmalari
    await message.answer(
        txt.BROADCAST_CONFIRM_PROMPT.format(total=len(user_ids)),
        reply_markup=broadcast_confirm_kb(),
    )


@router.callback_query(BroadcastCallback.filter(F.action == "cancel"))
async def cancel_broadcast(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await call.answer("Rad etildi va bekor qilindi.")
    await call.message.edit_text(txt.BROADCAST_CANCELLED)


@router.callback_query(
    BroadcastCallback.filter(F.action.in_({"ask_final_plain", "ask_final"}))
)
async def ask_final_plain_broadcast(
    call: CallbackQuery, state: FSMContext, repo: Repository
) -> None:
    data = await state.get_data()
    if not data.get("broadcast_chat_id") or not data.get("broadcast_message_id"):
        await call.answer(
            "Xatolik: Xabar topilmadi yoki bekor qilingan.", show_alert=True
        )
        return

    user_ids = await repo.get_all_user_ids()
    await call.answer()
    await call.message.edit_text(
        txt.BROADCAST_FINAL_CONFIRM_PLAIN.format(total=len(user_ids)),
        reply_markup=broadcast_final_confirm_kb(mode="plain"),
    )


@router.callback_query(BroadcastCallback.filter(F.action == "ask_final_pers"))
async def ask_final_pers_broadcast(
    call: CallbackQuery, state: FSMContext, repo: Repository
) -> None:
    data = await state.get_data()
    if not data.get("broadcast_chat_id") or not data.get("broadcast_message_id"):
        await call.answer(
            "Xatolik: Xabar topilmadi yoki bekor qilingan.", show_alert=True
        )
        return

    user_ids = await repo.get_all_user_ids()
    await call.answer()
    await call.message.edit_text(
        txt.BROADCAST_FINAL_CONFIRM_PERS.format(total=len(user_ids)),
        reply_markup=broadcast_final_confirm_kb(mode="pers"),
    )


@router.callback_query(
    BroadcastCallback.filter(F.action.in_({"final_send_plain", "final_send", "send"}))
)
async def execute_plain_broadcast(
    call: CallbackQuery, state: FSMContext, bot: Bot, repo: Repository
) -> None:
    data = await state.get_data()
    chat_id = data.get("broadcast_chat_id")
    message_id = data.get("broadcast_message_id")
    await state.clear()

    if not chat_id or not message_id:
        await call.answer("Xatolik: Xabar topilmadi.", show_alert=True)
        return

    await call.message.edit_text(txt.BROADCAST_STARTING)
    user_ids = await repo.get_all_user_ids()

    result = await broadcast_message(
        bot=bot,
        from_chat_id=chat_id,
        message_id=message_id,
        target_user_ids=user_ids,
    )

    await call.message.answer(
        txt.BROADCAST_REPORT.format(
            total=result.total,
            sent=result.sent,
            failed=result.failed,
            duration=result.duration,
        ),
        reply_markup=admin_reply_kb(),
    )


@router.callback_query(BroadcastCallback.filter(F.action == "final_send_pers"))
async def execute_personalized_broadcast(
    call: CallbackQuery, state: FSMContext, bot: Bot, repo: Repository
) -> None:
    data = await state.get_data()
    text_html = data.get("broadcast_text_html", "")
    photo_id = data.get("broadcast_photo_id")
    video_id = data.get("broadcast_video_id")
    animation_id = data.get("broadcast_animation_id")
    await state.clear()

    users_with_names = await repo.get_all_users_with_names()
    if not users_with_names:
        await call.answer("Foydalanuvchilar topilmadi.", show_alert=True)
        return

    await call.message.edit_text(txt.BROADCAST_STARTING)

    result = await broadcast_personalized_message(
        bot=bot,
        target_users=users_with_names,
        template_html=text_html,
        photo_file_id=photo_id,
        video_file_id=video_id,
        animation_file_id=animation_id,
    )

    await call.message.answer(
        txt.BROADCAST_REPORT.format(
            total=result.total,
            sent=result.sent,
            failed=result.failed,
            duration=result.duration,
        ),
        reply_markup=admin_reply_kb(),
    )
