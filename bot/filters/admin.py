from aiogram.filters import BaseFilter
from aiogram.types import CallbackQuery, Message

from bot.db.repositories import Repository


class IsAdminFilter(BaseFilter):
    def __init__(
        self, admin_ids: frozenset[int] | set[int] | list[int] | None = None
    ) -> None:
        self.admin_ids = (
            frozenset(admin_ids) if admin_ids is not None else frozenset()
        )

    async def __call__(
        self,
        event: Message | CallbackQuery,
        repo: Repository,
    ) -> bool:
        if not event.from_user:
            return False
        return await repo.is_admin(event.from_user.id, self.admin_ids)
