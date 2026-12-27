from bot.db.repositories.base_repo import BaseRepository


class EmojisRepoMixin(BaseRepository):
    async def save_custom_emoji(self, name: str, emoji_id: str) -> None:
        """Custom emoji ID sini bazada saqlaydi yoki yangilaydi."""
        await self._run(
            """
            INSERT INTO custom_emojis (name, emoji_id, updated_at)
            VALUES (?, ?, unixepoch())
            ON CONFLICT(name) DO UPDATE SET
                emoji_id = excluded.emoji_id,
                updated_at = unixepoch()
            """,
            name,
            emoji_id.strip(),
        )

    async def get_all_custom_emojis(self) -> dict[str, str]:
        """Barcha saqlangan custom emojilarni lug'at ko'rinishida qaytaradi."""
        rows = await self._all("SELECT name, emoji_id FROM custom_emojis")
        return {r[0]: r[1] for r in rows}
