from bot.db.repositories.base_repo import BaseRepository


class UsersRepoMixin(BaseRepository):
    async def get_all_user_ids(self) -> list[int]:
        rows = await self._all("SELECT tg_id FROM users")
        return [r[0] for r in rows]

    async def get_user(self, tg_id: int) -> tuple[int, str] | None:
        row = await self._one(
            "SELECT tg_id, full_name FROM users WHERE tg_id = ?", tg_id
        )
        return (row[0], row[1]) if row else None

    async def add_user(self, tg_id: int, full_name: str) -> bool:
        """True only for a brand new user."""
        return (
            await self._run(
                "INSERT OR IGNORE INTO users(tg_id, full_name) VALUES (?, ?)",
                tg_id,
                full_name,
            )
            == 1
        )

    async def add_referral(
        self, invitee: int, referrer: int, campaign_id: int
    ) -> None:
        await self._run(
            "INSERT OR IGNORE INTO referrals(invitee_id, referrer_id, "
            "campaign_id) SELECT ?, tg_id, ? FROM users "
            "WHERE tg_id = ? AND tg_id != ?",
            invitee,
            campaign_id,
            referrer,
            invitee,
        )

    async def confirm_referral(
        self, invitee: int, campaign_id: int
    ) -> int | None:
        """Confirm once; return referrer id if it was confirmed now."""
        rows = await self._all(
            "UPDATE referrals SET confirmed_at = unixepoch() "
            "WHERE invitee_id = ? AND campaign_id = ? "
            "AND confirmed_at IS NULL RETURNING referrer_id",
            invitee,
            campaign_id,
        )
        return rows[0][0] if rows else None

    async def count_referrals(self, user_id: int, campaign_id: int) -> int:
        row = await self._one(
            "SELECT COUNT(*) FROM referrals WHERE referrer_id = ? "
            "AND campaign_id = ? AND confirmed_at IS NOT NULL",
            user_id,
            campaign_id,
        )
        return row[0] if row else 0
