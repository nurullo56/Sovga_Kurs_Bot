from aiogram import Router

from bot.handlers.user import invite, join, start, statistics, subscription, verify

router = Router()
router.include_routers(
    verify.router,
    start.router,
    subscription.router,
    invite.router,
    statistics.router,
    join.router,
)

__all__ = ["router"]
