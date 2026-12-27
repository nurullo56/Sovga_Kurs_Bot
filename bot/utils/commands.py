import logging
from typing import Collection

from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeChat, BotCommandScopeDefault

log = logging.getLogger(__name__)


async def set_bot_profile(bot: Bot) -> None:
    """Botning nomi, bio va 'Bu bot nimalar qila oladi?' tavsifini xavfsiz o'rnatadi."""
    from bot.texts.user import BOT_DESCRIPTION, BOT_NAME, BOT_SHORT_DESCRIPTION

    try:
        current_name = await bot.get_my_name()
        if current_name.name != BOT_NAME:
            await bot.set_my_name(BOT_NAME)
    except Exception as e:
        log.debug("Bot nomi tekshirishda e'tibor: %s", e)

    try:
        current_short = await bot.get_my_short_description()
        if current_short.short_description != BOT_SHORT_DESCRIPTION:
            await bot.set_my_short_description(BOT_SHORT_DESCRIPTION)
    except Exception as e:
        log.debug("Bot bio tekshirishda e'tibor: %s", e)

    try:
        current_desc = await bot.get_my_description()
        if current_desc.description != BOT_DESCRIPTION:
            await bot.set_my_description(BOT_DESCRIPTION)
    except Exception as e:
        log.debug("Bot tavsifini tekshirishda e'tibor: %s", e)


async def set_bot_commands(bot: Bot, admin_ids: Collection[int]) -> None:
    # 1. Bot profil ma'lumotlarini yangilash
    await set_bot_profile(bot)

    # 2. Barcha oddiy foydalanuvchilar uchun faqat /start ko'rinadi
    user_commands = [
        BotCommand(command="start", description="Botni ishga tushirish 🚀"),
    ]
    await bot.set_my_commands(user_commands, scope=BotCommandScopeDefault())

    # Adminlar uchun /start, /admin, /setemojis va /cancel ko'rinadi
    admin_commands = [
        BotCommand(command="start", description="Botni ishga tushirish 🚀"),
        BotCommand(command="admin", description="⚙️ Admin panel"),
        BotCommand(command="setemojis", description="✨ Custom emojilarni sozlash"),
        BotCommand(command="cancel", description="🔙 Bekor qilish"),
    ]
    for admin_id in admin_ids:
        try:
            await bot.set_my_commands(
                admin_commands, scope=BotCommandScopeChat(chat_id=admin_id)
            )
        except Exception as e:
            log.warning("Admin %s uchun komandalar o'rnatilmadi: %s", admin_id, e)
