from typing import Collection

from aiogram import F, Router

from bot.filters.admin import IsAdminFilter
from bot.handlers.admin import (
    broadcast,
    channels_manage,
    courses_manage,
    emojis_wizard,
    main,
    welcome,
)
from bot.handlers.admin.admins_manage import create_admins_router


def create_router(admin_ids: Collection[int]) -> Router:
    root = Router()
    admin_filter = IsAdminFilter(admin_ids)
    root.message.filter(F.chat.type == "private", admin_filter)
    root.callback_query.filter(admin_filter)

    root.include_routers(
        emojis_wizard.router,
        main.router,
        channels_manage.router,
        courses_manage.router,
        create_admins_router(admin_ids),
        welcome.router,
        broadcast.router,
    )
    return root


__all__ = ["create_router"]
