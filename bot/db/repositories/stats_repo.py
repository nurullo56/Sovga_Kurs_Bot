from bot.db.repositories.base_repo import BaseRepository


class StatsRepoMixin(BaseRepository):
    async def get_stats(self) -> tuple[int, int, int]:
        """Returns (total_users, confirmed_referrals, total_grants)"""
        users = (await self._one("SELECT COUNT(*) FROM users"))[0]
        refs = (
            await self._one(
                "SELECT COUNT(*) FROM referrals WHERE confirmed_at IS NOT NULL"
            )
        )[0]
        grants = (await self._one("SELECT COUNT(*) FROM grants"))[0]
        return users, refs, grants
