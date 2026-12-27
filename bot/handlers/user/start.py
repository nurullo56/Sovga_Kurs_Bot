from aiogram import Bot, F, Router
from aiogram.filters import CommandObject, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.config import Config
from bot.db.repositories import Repository
from bot.keyboards.user import device_verify_kb, menu_kb
from bot.services import referral
from bot.services.subscription import gate
from bot.texts import user as txt

router = Router()
router.message.filter(F.chat.type == "private")


@router.message(CommandStart())
async def start(
    message: Message,
    command: CommandObject,
    bot: Bot,
    repo: Repository,
    state: FSMContext,
    config: Config,
) -> None:
    await state.clear()
    user = message.from_user
    await referral.register(repo, user.id, user.full_name, command.args)

    # 1. Agar xavfsizlik tekshiruv URL sozlangan bo'lsa va foydalanuvchi hali tekshirilmagan bo'lsa:
    if config.verify_app_url:
        is_verified = await repo.is_user_device_verified(user.id)
        if not is_verified:
            await message.answer(
                txt.PROMPT_DEVICE_VERIFY,
                reply_markup=device_verify_kb(config.verify_app_url),
            )
            return

    # 2. Qurilma tekshirilgan bo'lsa, homiy kanallar obunasi va tabriknoma posti
    if await gate(bot, repo, user):
        photo, text = await repo.get_welcome_post()
        caption = text if text else txt.DEFAULT_WELCOME_POST
        if photo:
            await message.answer_photo(
                photo=photo,
                caption=caption,
                reply_markup=menu_kb(),
            )
        else:
            await message.answer(caption, reply_markup=menu_kb())
