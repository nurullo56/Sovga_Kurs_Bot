from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.callbacks.admin import BroadcastCallback
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_BROADCAST,
    admin_reply_kb,
    broadcast_confirm_kb,
    cancel_reply_kb,
)
from bot.services.broadcast import broadcast_message
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt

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
    await state.update_data(
        broadcast_chat_id=message.chat.id,
        broadcast_message_id=message.message_id,
    )
    # 1. Admin uchun Preview
    await message.send_copy(chat_id=message.chat.id)
    # 2. Tasdiqlash
    await message.answer(
        txt.BROADCAST_CONFIRM_PROMPT.format(total=len(user_ids)),
        reply_markup=broadcast_confirm_kb(),
    )


@router.callback_query(BroadcastCallback.filter(F.action == "cancel"))
async def cancel_broadcast(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await call.answer("Bekor qilindi.")
    await call.message.edit_text(txt.CANCELLED)


@router.callback_query(BroadcastCallback.filter(F.action == "send"))
async def execute_broadcast(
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
