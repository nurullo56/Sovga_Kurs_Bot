from aiogram import Router

from bot.handlers.user import invite, join, start, stats, subscription

router = Router()
router.include_routers(
    start.router,
    subscription.router,
    invite.router,
    stats.router,
    join.router,
)

__all__ = ["router"]
