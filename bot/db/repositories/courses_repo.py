from bot.db.models import Course
from bot.db.repositories.base_repo import BaseRepository

COURSE_COLS = "c.id, c.title, c.required_refs, c.chat_id"


class CoursesRepoMixin(BaseRepository):
    async def add_course(
        self, campaign_id: int, title: str, required: int, chat_id: int
    ) -> None:
        await self._run(
            "INSERT INTO courses(campaign_id, title, required_refs, chat_id) "
            "VALUES (?, ?, ?, ?)",
            campaign_id,
            title,
            required,
            chat_id,
        )

    async def courses(self, campaign_id: int) -> list[Course]:
        rows = await self._all(
            f"SELECT {COURSE_COLS} FROM courses c WHERE c.campaign_id = ? "
            "AND c.is_active = 1 ORDER BY c.required_refs",
            campaign_id,
        )
        return [Course(*r) for r in rows]

    async def disable_course(self, course_id: int) -> None:
        await self._run(
            "UPDATE courses SET is_active = 0 WHERE id = ?", course_id
        )

    async def get_course(self, course_id: int) -> Course | None:
        row = await self._one(
            f"SELECT {COURSE_COLS} FROM courses c WHERE c.id = ?", course_id
        )
        return Course(*row) if row else None

    async def update_course_required_refs(
        self, course_id: int, new_required: int
    ) -> None:
        await self._run(
            "UPDATE courses SET required_refs = ? WHERE id = ?",
            new_required,
            course_id,
        )

    async def grant(self, user_id: int, course_id: int) -> bool:
        return (
            await self._run(
                "INSERT OR IGNORE INTO grants VALUES (?, ?)", user_id, course_id
            )
            == 1
        )

    async def granted_courses(self, user_id: int) -> list[Course]:
        rows = await self._all(
            f"SELECT {COURSE_COLS} FROM grants g "
            "JOIN courses c ON c.id = g.course_id WHERE g.user_id = ?",
            user_id,
        )
        return [Course(*r) for r in rows]

    async def is_course_chat(self, chat_id: int) -> bool:
        return bool(
            await self._one("SELECT 1 FROM courses WHERE chat_id = ?", chat_id)
        )
