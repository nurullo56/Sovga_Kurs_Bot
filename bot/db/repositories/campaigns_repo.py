from time import time

from bot.db.models import Campaign
from bot.db.repositories.base_repo import BaseRepository


class CampaignsRepoMixin(BaseRepository):
    async def current_campaign(self) -> Campaign | None:
        row = await self._one(
            "SELECT id, starts_at, ends_at FROM campaigns "
            "ORDER BY id DESC LIMIT 1"
        )
        return Campaign(*row) if row else None

    async def save_campaign(self, starts_at: int, ends_at: int) -> None:
        """Edit the unfinished campaign, otherwise open a new one."""
        current = await self.current_campaign()
        if current and current.ends_at > time():
            await self._run(
                "UPDATE campaigns SET starts_at = ?, ends_at = ? "
                "WHERE id = ?",
                starts_at,
                ends_at,
                current.id,
            )
        else:
            await self._run(
                "INSERT INTO campaigns(starts_at, ends_at) VALUES (?, ?)",
                starts_at,
                ends_at,
            )
