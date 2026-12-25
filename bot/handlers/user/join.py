from aiogram import Router
from aiogram.types import ChatJoinRequest

from bot.db.repositories import Repository

router = Router()


@router.chat_join_request()
async def join_request(request: ChatJoinRequest, repo: Repository) -> None:
    if not await repo.is_course_chat(request.chat.id):
        return
    granted = await repo.granted_courses(request.from_user.id)
    if any(c.chat_id == request.chat.id for c in granted):
        await request.approve()
    else:
        await request.decline()
