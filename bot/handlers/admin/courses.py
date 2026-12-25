from datetime import datetime

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, MessageOriginChannel

from bot.callbacks.admin import CourseActionCallback
from bot.config import TZ
from bot.db.repositories import Repository
from bot.keyboards.admin import (
    BTN_ADD_COURSE,
    BTN_COURSE_MGMT,
    BTN_EDIT_COURSE,
    BTN_LIST_COURSES,
    back_to_course_kb,
    cancel_reply_kb,
    course_mgmt_reply_kb,
    course_options_kb,
    courses_list_kb,
)
from bot.states.admin import AdminForm as Form
from bot.texts import admin as txt

router = Router()


@router.message(F.text == BTN_COURSE_MGMT)
async def course_mgmt(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        txt.COURSE_MGMT_TITLE, reply_markup=course_mgmt_reply_kb()
    )


@router.message(F.text == BTN_ADD_COURSE)
async def ask_course(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    campaign = await repo.current_campaign()
    if not campaign or campaign.ends_at <= datetime.now(TZ).timestamp():
        await message.answer(txt.ASK_CAMPAIGN_FIRST)
        return
    await state.set_state(Form.course_info)
    await message.answer(txt.ASK_COURSE_INFO, reply_markup=cancel_reply_kb())


@router.message(Form.course_info, F.text)
async def course_info(message: Message, state: FSMContext) -> None:
    required, _, title = message.text.partition(" ")
    if not (required.isdecimal() and int(required) and title.strip()):
        await message.answer(txt.COURSE_INFO_ERROR)
        return
    await state.update_data(required=int(required), title=title.strip())
    await state.set_state(Form.course_post)
    await message.answer(txt.ASK_COURSE_POST, reply_markup=cancel_reply_kb())


@router.message(Form.course_post, F.forward_origin)
async def add_course(
    message: Message, state: FSMContext, bot: Bot, repo: Repository
) -> None:
    origin = message.forward_origin
    if not isinstance(origin, MessageOriginChannel):
        await message.answer(txt.FORWARD_FROM_CHANNEL)
        return
    try:
        member = await bot.get_chat_member(origin.chat.id, bot.id)
    except TelegramAPIError:
        member = None
    if not getattr(member, "can_invite_users", False):
        await message.answer(txt.NEED_INVITE_PERMISSION)
        return
    data = await state.get_data()
    campaign = await repo.current_campaign()
    if not campaign:
        await message.answer(txt.ASK_CAMPAIGN_FIRST)
        return
    await repo.add_course(
        campaign.id, data["title"], data["required"], origin.chat.id
    )
    await state.clear()
    await message.answer(txt.COURSE_SUCCESS, reply_markup=course_mgmt_reply_kb())


@router.message(F.text.in_({BTN_EDIT_COURSE, BTN_LIST_COURSES}))
async def list_or_edit_courses(message: Message, repo: Repository) -> None:
    campaign = await repo.current_campaign()
    if not campaign:
        await message.answer(txt.NO_COURSES)
        return
    courses = await repo.courses(campaign.id)
    if not courses:
        await message.answer(txt.NO_COURSES)
        return
    await message.answer(
        txt.COURSES_LIST_HEADER,
        reply_markup=courses_list_kb(courses),
    )


@router.callback_query(CourseActionCallback.filter(F.action == "select"))
async def select_course(
    call: CallbackQuery, callback_data: CourseActionCallback, repo: Repository
) -> None:
    await call.answer()
    course = await repo.get_course(callback_data.course_id)
    if not course:
        await call.message.edit_text(txt.NO_COURSES)
        return
    await call.message.edit_text(
        txt.COURSE_DETAIL.format(
            title=course.title, required=course.required_refs
        ),
        reply_markup=course_options_kb(course.id),
    )


@router.callback_query(CourseActionCallback.filter(F.action == "edit"))
async def ask_edit_refs(
    call: CallbackQuery,
    callback_data: CourseActionCallback,
    state: FSMContext,
    repo: Repository,
) -> None:
    await call.answer()
    course = await repo.get_course(callback_data.course_id)
    if not course:
        await call.message.edit_text(txt.NO_COURSES)
        return
    await state.set_state(Form.edit_course_refs)
    await state.update_data(course_id=course.id, course_title=course.title)
    await call.message.edit_text(
        f"📚 <b>{course.title}</b>\n\n{txt.ASK_NEW_COURSE_REFS}",
        reply_markup=back_to_course_kb(course.id),
    )


@router.message(Form.edit_course_refs, F.text)
async def save_new_refs(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    text = message.text.strip()
    if not (text.isdecimal() and int(text) > 0):
        await message.answer(txt.INVALID_REFS_NUMBER)
        return
    new_refs = int(text)
    data = await state.get_data()
    course_id = data["course_id"]
    course_title = data["course_title"]
    await repo.update_course_required_refs(course_id, new_refs)
    await state.clear()
    await message.answer(
        txt.COURSE_REFS_UPDATED.format(title=course_title, required=new_refs),
        reply_markup=course_mgmt_reply_kb(),
    )


@router.callback_query(CourseActionCallback.filter(F.action == "del"))
async def delete_course(
    call: CallbackQuery, callback_data: CourseActionCallback, repo: Repository
) -> None:
    await repo.disable_course(callback_data.course_id)
    await call.answer("Kurs o‘chirildi! ✅", show_alert=True)
    campaign = await repo.current_campaign()
    courses = await repo.courses(campaign.id) if campaign else []
    if not courses:
        await call.message.edit_text(txt.NO_COURSES)
        return
    await call.message.edit_text(
        txt.COURSES_LIST_HEADER,
        reply_markup=courses_list_kb(courses),
    )


@router.callback_query(CourseActionCallback.filter(F.action == "back_to_list"))
async def back_to_courses_list(call: CallbackQuery, repo: Repository) -> None:
    await call.answer()
    campaign = await repo.current_campaign()
    courses = await repo.courses(campaign.id) if campaign else []
    if not courses:
        await call.message.edit_text(txt.NO_COURSES)
        return
    await call.message.edit_text(
        txt.COURSES_LIST_HEADER,
        reply_markup=courses_list_kb(courses),
    )
