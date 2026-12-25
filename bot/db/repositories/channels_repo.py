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
