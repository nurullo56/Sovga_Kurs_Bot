from typing import Collection

from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.callbacks.admin import DeleteItemCallback
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_ADD_ADMIN,
    BTN_ADMIN_MGMT,
    BTN_DEL_ADMIN,
    BTN_LIST_ADMINS,
    admin_mgmt_reply_kb,
    admins_delete_kb,
    cancel_reply_kb,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt
from bot.utils.commands import set_bot_commands


def create_admins_router(root_admin_ids: Collection[int]) -> Router:
    router = Router()
    root_ids = frozenset(root_admin_ids)

    @router.message(F.text == BTN_ADMIN_MGMT)
    async def admin_mgmt(message: Message, state: FSMContext) -> None:
        await state.clear()
        await message.answer(
            txt.ADMIN_MGMT_TITLE, reply_markup=admin_mgmt_reply_kb()
        )

    @router.message(F.text == BTN_ADD_ADMIN)
    async def ask_admin(message: Message, state: FSMContext) -> None:
        await state.set_state(Form.add_admin)
        await message.answer(txt.ASK_ADMIN_ID, reply_markup=cancel_reply_kb())

    @router.message(Form.add_admin)
    async def save_admin(
        message: Message, state: FSMContext, bot: Bot, repo: Repository
    ) -> None:
        new_id: int | None = None
        if message.forward_from:
            new_id = message.forward_from.id
        elif message.text and message.text.strip().isdecimal():
            new_id = int(message.text.strip())

        if not new_id or new_id <= 0:
            await message.answer(txt.INVALID_ADMIN_ID)
            return

        if await repo.is_admin(new_id, root_ids):
            await message.answer(txt.ADMIN_ALREADY_EXISTS)
            return

        await repo.add_admin(new_id, message.from_user.id)
        await state.clear()

        # Yangi admin uchun buyruqlar menyusini o'rnatish
        all_admins = await repo.get_all_admin_ids(root_ids)
        await set_bot_commands(bot, all_admins)

        await message.answer(
            txt.ADMIN_ADDED_SUCCESS.format(admin_id=new_id),
            reply_markup=admin_mgmt_reply_kb(),
        )

    @router.message(F.text == BTN_DEL_ADMIN)
    async def del_admin_prompt(message: Message, repo: Repository) -> None:
        db_admins = await repo.get_db_admins()
        if not db_admins:
            await message.answer(txt.NO_DB_ADMINS_TO_DELETE)
            return
        await message.answer(
            txt.DELETE_ADMIN_PROMPT,
            reply_markup=admins_delete_kb(db_admins),
        )

    @router.callback_query(DeleteItemCallback.filter(F.kind == "adm"))
    async def delete_admin_handler(
        call: CallbackQuery,
        callback_data: DeleteItemCallback,
        bot: Bot,
        repo: Repository,
    ) -> None:
        target_id = callback_data.item_id
        if target_id in root_ids:
            await call.answer(txt.CANNOT_DELETE_ROOT_ADMIN, show_alert=True)
            return
        await repo.delete_admin(target_id)
        await call.answer(txt.ADMIN_DELETED_SUCCESS, show_alert=True)

        # Menyuni yangilash
        all_admins = await repo.get_all_admin_ids(root_ids)
        await set_bot_commands(bot, all_admins)

        db_admins = await repo.get_db_admins()
        if not db_admins:
            await call.message.edit_text(txt.NO_DB_ADMINS_TO_DELETE)
            return
        await call.message.edit_text(
            txt.DELETE_ADMIN_PROMPT,
            reply_markup=admins_delete_kb(db_admins),
        )

    @router.message(F.text == BTN_LIST_ADMINS)
    async def list_admins(message: Message, repo: Repository) -> None:
        db_admins = await repo.get_db_admins()
        items = [
            f"👑 <code>{root_id}</code> (Asosiy admin)" for root_id in root_ids
        ]
        for extra_id in db_admins:
            items.append(f"👤 <code>{extra_id}</code> (Yordamchi admin)")
        formatted = "\n".join(items)
        await message.answer(
            txt.ADMINS_LIST_HEADER.format(items=formatted),
        )

    return router
