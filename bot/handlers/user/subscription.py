from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InputMediaPhoto

from bot.callbacks.user import UserActionCallback
from bot.db.repositories import Repository
from bot.keyboards.user import menu_kb
from bot.services import referral
from bot.services.subscription import missing_channels
from bot.texts import user as txt

router = Router()


@router.callback_query(UserActionCallback.filter(F.action == "check"))
@router.callback_query(F.data == "check")
async def check(call: CallbackQuery, bot: Bot, repo: Repository) -> None:
    if missing := await missing_channels(bot, repo, call.from_user.id):
        await call.answer(txt.NOT_SUBSCRIBED_ALERT, show_alert=True)
        return
    await referral.confirm(bot, repo, call.from_user.id)
    await call.answer("Obuna tasdiqlandi! ✅")

    photo, text = await repo.get_welcome_post()
    caption = text if text else txt.DEFAULT_WELCOME_POST

    if photo:
        await bot.send_photo(
            call.from_user.id,
            photo=photo,
            caption=caption,
            reply_markup=menu_kb(),
        )
    else:
        await bot.send_message(
            call.from_user.id,
            caption,
            reply_markup=menu_kb(),
        )


@router.callback_query(UserActionCallback.filter(F.action == "welcome"))
@router.callback_query(F.data == "welcome")
async def back_to_welcome(
    call: CallbackQuery, bot: Bot, repo: Repository
) -> None:
    await call.answer()
    photo, text = await repo.get_welcome_post()
    caption = text if text else txt.DEFAULT_WELCOME_POST
    try:
        if photo:
            if call.message.photo:
                await call.message.edit_media(
                    media=InputMediaPhoto(
                        media=photo, caption=caption, parse_mode="HTML"
                    ),
                    reply_markup=menu_kb(),
                )
            else:
                await call.message.delete()
                await bot.send_photo(
                    call.from_user.id,
                    photo=photo,
                    caption=caption,
                    reply_markup=menu_kb(),
                )
        else:
            if call.message.photo:
                await call.message.delete()
                await bot.send_message(
                    call.from_user.id,
                    caption,
                    reply_markup=menu_kb(),
                )
            else:
                await call.message.edit_text(text=caption, reply_markup=menu_kb())
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e).lower():
            pass
    except Exception:
        pass
