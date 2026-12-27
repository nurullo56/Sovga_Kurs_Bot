from aiogram.fsm.state import State, StatesGroup


class AdminForm(StatesGroup):
    campaign = State()
    channel = State()
    course_info = State()
    course_post = State()
    edit_course_refs = State()
    add_admin = State()
    broadcast_message = State()
    welcome_post = State()
    subscribe_post = State()
    invite_post = State()
    custom_emoji_step = State()
