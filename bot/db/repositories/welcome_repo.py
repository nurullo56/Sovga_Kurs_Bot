from bot.db.repositories.base_repo import BaseRepository


class WelcomeRepoMixin(BaseRepository):
    async def get_welcome_post(self) -> tuple[str | None, str | None]:
        """Qaytadi: (photo_file_id, caption). Agar hali sozlanmagan bo'lsa (None, None)."""
        row = await self._one(
            "SELECT photo_file_id, caption FROM welcome_post WHERE id = 1"
        )
        if row:
            return row[0], row[1]
        return None, None

    async def save_welcome_post(
        self, photo_file_id: str | None, caption: str
    ) -> None:
        await self._run(
            "INSERT INTO welcome_post (id, photo_file_id, caption, updated_at) "
            "VALUES (1, ?, ?, unixepoch()) "
            "ON CONFLICT(id) DO UPDATE SET "
            "photo_file_id = excluded.photo_file_id, "
            "caption = excluded.caption, "
            "updated_at = unixepoch()",
            photo_file_id,
            caption,
        )

    async def reset_welcome_post(self) -> None:
        """Standart andozaga qaytarish uchun maxsus postni o'chiradi."""
        await self._run("DELETE FROM welcome_post WHERE id = 1")

    async def get_invite_post(self) -> tuple[str | None, str | None]:
        """Qaytadi: (photo_file_id, caption). Agar hali sozlanmagan bo'lsa (None, None)."""
        row = await self._one(
            "SELECT photo_file_id, caption FROM invite_post WHERE id = 1"
        )
        if row:
            return row[0], row[1]
        return None, None

    async def save_invite_post(
        self, photo_file_id: str | None, caption: str | None
    ) -> None:
        await self._run(
            "INSERT INTO invite_post (id, photo_file_id, caption, updated_at) "
            "VALUES (1, ?, ?, unixepoch()) "
            "ON CONFLICT(id) DO UPDATE SET "
            "photo_file_id = excluded.photo_file_id, "
            "caption = excluded.caption, "
            "updated_at = unixepoch()",
            photo_file_id,
            caption,
        )

    async def reset_invite_post(self) -> None:
        """Standart andozaga qaytarish uchun 2-sahifa maxsus postini o'chiradi."""
        await self._run("DELETE FROM invite_post WHERE id = 1")
