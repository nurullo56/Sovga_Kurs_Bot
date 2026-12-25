import logging
from typing import Collection

from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeChat, BotCommandScopeDefault

log = logging.getLogger(__name__)


async def set_bot_commands(bot: Bot, admin_ids: Collection[int]) -> None:
    # Barcha oddiy foydalanuvchilar uchun faqat /start ko'rinadi
    user_commands = [
        BotCommand(command="start", description="Botni ishga tushirish 🚀"),
    ]
    await bot.set_my_commands(user_commands, scope=BotCommandScopeDefault())

    # Adminlar uchun /start, /admin va /cancel ko'rinadi
    admin_commands = [
        BotCommand(command="start", description="Botni ishga tushirish 🚀"),
        BotCommand(command="admin", description="⚙️ Admin panel"),
        BotCommand(command="cancel", description="🔙 Bekor qilish"),
    ]
    for admin_id in admin_ids:
        try:
            await bot.set_my_commands(
                admin_commands, scope=BotCommandScopeChat(chat_id=admin_id)
            )
        except Exception as e:
            log.warning("Admin %s uchun komandalar o'rnatilmadi: %s", admin_id, e)
