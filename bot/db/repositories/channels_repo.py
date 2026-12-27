from bot.db.models import Channel
from bot.db.repositories.base_repo import BaseRepository


class ChannelsRepoMixin(BaseRepository):
    async def channels(self) -> list[Channel]:
        rows = await self._all(
            "SELECT chat_id, title, invite_link FROM required_channels"
        )
        return [Channel(*r) for r in rows]

    async def add_channel(self, channel: Channel) -> None:
        await self._run(
            "INSERT OR REPLACE INTO required_channels VALUES (?, ?, ?)",
            channel.chat_id,
            channel.title,
            channel.invite_link,
        )

    async def delete_channel(self, chat_id: int) -> None:
        await self._run(
            "DELETE FROM required_channels WHERE chat_id = ?", chat_id
        )

    async def is_required_channel(self, chat_id: int) -> bool:
        """Kanal homiy majburiy kanallar ro'yxatida borligini tekshiradi."""
        row = await self._one(
            "SELECT chat_id FROM required_channels WHERE chat_id = ?", chat_id
        )
        return row is not None

    async def get_subscribe_post(self) -> tuple[str | None, str | None]:
        """Qaytadi: (photo_file_id, caption). Agar sozlanmagan bo'lsa (None, None)."""
        row = await self._one(
            "SELECT photo_file_id, caption FROM subscribe_post WHERE id = 1"
        )
        if row:
            return row[0], row[1]
        return None, None

    async def save_subscribe_post(
        self, photo_file_id: str | None, caption: str
    ) -> None:
        await self._run(
            "INSERT INTO subscribe_post (id, photo_file_id, caption, updated_at) "
            "VALUES (1, ?, ?, unixepoch()) "
            "ON CONFLICT(id) DO UPDATE SET "
            "photo_file_id = excluded.photo_file_id, "
            "caption = excluded.caption, "
            "updated_at = unixepoch()",
            photo_file_id,
            caption,
        )

    async def reset_subscribe_post(self) -> None:
        await self._run("DELETE FROM subscribe_post WHERE id = 1")
