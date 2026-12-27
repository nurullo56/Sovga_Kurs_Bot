from bot.db.repositories.base_repo import BaseRepository


class RemindersRepoMixin(BaseRepository):
    async def reminder_targets(
        self, campaign_id: int
    ) -> list[tuple[int, int, int, str]]:
        """(user_id, invited, course_id, title): nearest locked course."""
        rows = await self._all(
            """
            WITH statistics AS (
                SELECT referrer_id AS uid, COUNT(*) AS n FROM referrals
                WHERE campaign_id = ?1 AND confirmed_at IS NOT NULL
                GROUP BY referrer_id
            )
            SELECT s.uid, s.n, c.id, c.title, MIN(c.required_refs)
            FROM statistics s JOIN courses c
              ON c.campaign_id = ?1 AND c.is_active = 1
             AND c.required_refs > s.n
            GROUP BY s.uid
            """,
            campaign_id,
        )
        sent = set(await self._all("SELECT user_id, course_id FROM reminders"))
        return [r[:4] for r in rows if (r[0], r[2]) not in sent]

    async def inactivity_reminder_targets(
        self,
        campaign_id: int,
        inactivity_seconds: int = 43200,
        cooldown_seconds: int = 86400,
    ) -> list[tuple[int, int, int, str, int]]:
        """
        Returns (user_id, invited, course_id, title, need) for users who:
        - Have a locked active course in this campaign
        - Have been inactive for >= inactivity_seconds
        - Haven't been reminded for this course within cooldown_seconds
        """
        return await self._all(
            """
            WITH user_statistics AS (
                SELECT
                    u.tg_id AS uid,
                    COUNT(r.invitee_id) AS n,
                    COALESCE(MAX(r.confirmed_at), u.created_at) AS last_active
                FROM users u
                LEFT JOIN referrals r
                    ON r.referrer_id = u.tg_id
                    AND r.campaign_id = ?1
                    AND r.confirmed_at IS NOT NULL
                GROUP BY u.tg_id
            )
            SELECT
                s.uid,
                s.n,
                c.id,
                c.title,
                c.required_refs - s.n AS need
            FROM user_statistics s
            JOIN courses c
                ON c.campaign_id = ?1
                AND c.is_active = 1
                AND c.required_refs > s.n
            LEFT JOIN reminders rem
                ON rem.user_id = s.uid AND rem.course_id = c.id
            WHERE s.last_active <= (unixepoch() - ?2)
              AND (rem.reminded_at IS NULL OR rem.reminded_at <= (unixepoch() - ?3))
            GROUP BY s.uid
            HAVING c.required_refs = MIN(c.required_refs)
            """,
            campaign_id,
            inactivity_seconds,
            cooldown_seconds,
        )

    async def mark_reminded(self, user_id: int, course_id: int) -> None:
        await self._run(
            "INSERT INTO reminders(user_id, course_id, reminded_at) VALUES (?, ?, unixepoch()) "
            "ON CONFLICT(user_id, course_id) DO UPDATE SET reminded_at = unixepoch()",
            user_id,
            course_id,
        )
