from typing import Collection

from bot.db.repositories.base_repo import BaseRepository


class AdminsRepoMixin(BaseRepository):
    async def is_admin(
        self, user_id: int, root_admin_ids: Collection[int]
    ) -> bool:
        if user_id in root_admin_ids:
            return True
        return bool(
            await self._one("SELECT 1 FROM admins WHERE tg_id = ?", user_id)
        )

    async def add_admin(self, tg_id: int, added_by: int) -> bool:
        return (
            await self._run(
                "INSERT OR IGNORE INTO admins(tg_id, added_by) VALUES (?, ?)",
                tg_id,
                added_by,
            )
            == 1
        )

    async def delete_admin(self, tg_id: int) -> None:
        await self._run("DELETE FROM admins WHERE tg_id = ?", tg_id)

    async def get_db_admins(self) -> list[int]:
        rows = await self._all(
            "SELECT tg_id FROM admins ORDER BY created_at DESC"
        )
        return [r[0] for r in rows]

    async def get_all_admin_ids(
        self, root_admin_ids: Collection[int]
    ) -> frozenset[int]:
        db_admins = set(await self.get_db_admins())
        return frozenset(root_admin_ids) | db_admins
