from datetime import datetime, timedelta

from bot.db.repositories.base_repo import BaseRepository


class StatisticsRepoMixin(BaseRepository):
    async def get_statistics(self) -> tuple[int, int, int]:
        """Returns (total_users, confirmed_referrals, total_grants)"""
        users = (await self._one("SELECT COUNT(*) FROM users"))[0] or 0
        refs = (
            await self._one(
                "SELECT COUNT(*) FROM referrals WHERE confirmed_at IS NOT NULL AND is_active = 1"
            )
        )[0] or 0
        grants = (await self._one("SELECT COUNT(*) FROM grants"))[0] or 0
        return users, refs, grants



    async def get_daily_growth(self, days: int = 7) -> list[tuple[str, int]]:
        """Returns list of (date_str, new_users_count) for the last `days` days."""
        now = datetime.now()
        date_map: dict[str, tuple[str, int]] = {}
        for i in range(days - 1, -1, -1):
            d = now - timedelta(days=i)
            key = d.strftime("%Y-%m-%d")
            label = d.strftime("%d.%m")
            date_map[key] = (label, 0)

        rows = await self._all(
            """
            SELECT date(created_at, 'unixepoch', 'localtime') as day, COUNT(*)
            FROM users
            WHERE created_at >= unixepoch('now', ? || ' days')
            GROUP BY day
            ORDER BY day ASC
            """,
            f"-{days}",
        )
        for day_str, count in rows:
            if day_str in date_map:
                label = date_map[day_str][0]
                date_map[day_str] = (label, count)

        return list(date_map.values())

    async def get_course_statistics(self) -> list[tuple[str, int]]:
        """Returns list of (course_title, grants_count) for active courses."""
        return await self._all(
            """
            SELECT c.title, COUNT(g.user_id) as total_grants
            FROM courses c
            LEFT JOIN grants g ON c.id = g.course_id
            WHERE c.is_active = 1
            GROUP BY c.id
            ORDER BY c.required_refs ASC
            """
        )



    async def get_conversion_statistics(self) -> dict[str, int | float]:
        """Returns detailed conversion and funnel statistics."""
        total_users = (await self._one("SELECT COUNT(*) FROM users"))[0] or 0
        total_refs = (await self._one("SELECT COUNT(*) FROM referrals"))[0] or 0
        confirmed_refs = (
            await self._one(
                "SELECT COUNT(*) FROM referrals WHERE confirmed_at IS NOT NULL AND is_active = 1"
            )
        )[0] or 0
        total_grants = (await self._one("SELECT COUNT(*) FROM grants"))[0] or 0

        conv_rate = (
            round((confirmed_refs / total_users) * 100, 1) if total_users > 0 else 0.0
        )
        return {
            "total_users": total_users,
            "total_refs": total_refs,
            "confirmed_refs": confirmed_refs,
            "total_grants": total_grants,
            "conversion_rate": conv_rate,
        }





