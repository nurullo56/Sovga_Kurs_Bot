import json
import logging

from aiogram import Bot, F, Router
from aiogram.types import Message, ReplyKeyboardRemove

from bot.db.repositories import Repository
from bot.keyboards.user import menu_kb
from bot.services.subscription import gate
from bot.texts import user as txt

log = logging.getLogger(__name__)

router = Router()
router.message.filter(F.chat.type == "private")


@router.message(F.web_app_data)
async def process_device_verification(
    message: Message, bot: Bot, repo: Repository
) -> None:
    user = message.from_user
    data_str = message.web_app_data.data
    try:
        data = json.loads(data_str)
        dev_id = str(data.get("dev_id", "")).strip()
    except Exception as e:
        log.warning("WebAppData parse error user %s: %s", user.id, e)
        dev_id = ""

    if not dev_id:
        dev_id = f"dev-fallback-{user.id}"

    # Qurilmani bazaga kiritish va tekshirish
    is_clean_device = await repo.register_device(user.id, dev_id)

    if not is_clean_device:
        # Multi-akkaunt: Bitta telefondan ikkinchi profil kirgani aniqlandi!
        await repo.cancel_fake_referral(user.id)
        await message.answer(
            txt.DEVICE_MULTI_ACCOUNT_WARNING,
            reply_markup=ReplyKeyboardRemove(),
        )
    else:
        await message.answer(
            txt.DEVICE_VERIFIED_SUCCESS,
            reply_markup=ReplyKeyboardRemove(),
        )

    # Qurilma tasdiqlangach, obuna darvozasi va xush kelibsiz posti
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
