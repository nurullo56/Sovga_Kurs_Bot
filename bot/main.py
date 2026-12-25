import asyncio
import logging
import sys
from pathlib import Path
from typing import Collection

# Loyiha ildizini sys.path ga qo'shish (istalgan papkadan ishga tushirish imkoni uchun)
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import load_config
from bot.db.repositories import Repository
from bot.handlers import admin, errors, user
from bot.middlewares import EventLoggingMiddleware, ThrottlingMiddleware
from bot.services.scheduler import run_scheduler
from bot.texts.admin import BOT_SHUTDOWN_MSG, BOT_STARTUP_MSG
from bot.utils.commands import set_bot_commands


async def notify_admins(
    bot: Bot, admin_ids: Collection[int], text: str
) -> None:
    for admin_id in admin_ids:
        try:
            await bot.send_message(admin_id, text)
        except Exception:
            pass


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    config = load_config()
    repo = await Repository.connect(config.db_path)
    bot = Bot(
        config.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    dp = Dispatcher(repo=repo)

    # Middleware'larni ro'yxatdan o'tkazish
    dp.update.outer_middleware(EventLoggingMiddleware())
    dp.message.middleware(ThrottlingMiddleware(rate_limit=0.5))
    dp.callback_query.middleware(ThrottlingMiddleware(rate_limit=0.5))

    # Routerlarni ulash
    dp.include_routers(
        admin.create_router(config.admin_ids),
        user.router,
        errors.router,
    )

    scheduler = asyncio.create_task(run_scheduler(bot, repo))
    all_admins = await repo.get_all_admin_ids(config.admin_ids)
    await set_bot_commands(bot, all_admins)
    await notify_admins(bot, all_admins, BOT_STARTUP_MSG)

    try:
        await dp.start_polling(
            bot, allowed_updates=dp.resolve_used_update_types()
        )
    finally:
        scheduler.cancel()
        try:
            await notify_admins(bot, all_admins, BOT_SHUTDOWN_MSG)
        except Exception:
            pass
        await repo.close()


if __name__ == "__main__":
    asyncio.run(main())
