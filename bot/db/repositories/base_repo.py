from pathlib import Path
from typing import Any, Self

import aiosqlite


class BaseRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self._db = conn

    @classmethod
    async def connect(cls, path: str) -> Self:
        conn = await aiosqlite.connect(path, isolation_level=None)
        await conn.execute("PRAGMA journal_mode=WAL")
        await conn.execute("PRAGMA foreign_keys=ON")
        schema = Path(__file__).resolve().parent.parent / "schema.sql"
        await conn.executescript(schema.read_text(encoding="utf-8"))
        try:
            await conn.execute(
                "ALTER TABLE reminders ADD COLUMN reminded_at INTEGER NOT NULL DEFAULT (unixepoch())"
            )
        except Exception:
            pass
        try:
            await conn.execute(
                "ALTER TABLE referrals ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1"
            )
        except Exception:
            pass
        try:
            await conn.execute(
                "ALTER TABLE referrals ADD COLUMN unsubscribed_at INTEGER"
            )
        except Exception:
            pass
        try:
            await conn.execute(
                "CREATE TABLE IF NOT EXISTS invite_post ("
                "id INTEGER PRIMARY KEY CHECK (id = 1), "
                "photo_file_id TEXT, "
                "caption TEXT, "
                "updated_at INTEGER NOT NULL DEFAULT (unixepoch()))"
            )
        except Exception:
            pass
        return cls(conn)

    async def close(self) -> None:
        await self._db.close()

    async def _all(self, sql: str, *args: Any) -> list[tuple]:
        async with self._db.execute(sql, args) as cur:
            return list(await cur.fetchall())

    async def _one(self, sql: str, *args: Any) -> tuple | None:
        async with self._db.execute(sql, args) as cur:
            return await cur.fetchone()

    async def _run(self, sql: str, *args: Any) -> int:
        async with self._db.execute(sql, args) as cur:
            return cur.rowcount
