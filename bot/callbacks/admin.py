from aiogram.filters.callback_data import CallbackData


class AdminNavCallback(CallbackData, prefix="adm"):
    action: str


class DeleteItemCallback(CallbackData, prefix="del"):
    kind: str
    item_id: int


class CourseActionCallback(CallbackData, prefix="crs"):
    action: str
    course_id: int


class BroadcastCallback(CallbackData, prefix="bc"):
    action: str


class WelcomeActionCallback(CallbackData, prefix="wlc"):
    action: str
    page: int = 1


class SubscribeMsgCallback(CallbackData, prefix="subm"):
    action: str
