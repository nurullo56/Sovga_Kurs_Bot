from bot.db.models import Campaign, Channel, Course
from bot.db.repositories.admins_repo import AdminsRepoMixin
from bot.db.repositories.base_repo import BaseRepository
from bot.db.repositories.campaigns_repo import CampaignsRepoMixin
from bot.db.repositories.channels_repo import ChannelsRepoMixin
from bot.db.repositories.courses_repo import CoursesRepoMixin
from bot.db.repositories.devices_repo import DevicesRepoMixin
from bot.db.repositories.emojis_repo import EmojisRepoMixin
from bot.db.repositories.reminders_repo import RemindersRepoMixin
from bot.db.repositories.statistics_repo import StatisticsRepoMixin
from bot.db.repositories.users_repo import UsersRepoMixin
from bot.db.repositories.welcome_repo import WelcomeRepoMixin


class Repository(
    UsersRepoMixin,
    CampaignsRepoMixin,
    CoursesRepoMixin,
    ChannelsRepoMixin,
    AdminsRepoMixin,
    RemindersRepoMixin,
    DevicesRepoMixin,
    EmojisRepoMixin,
    StatisticsRepoMixin,
    WelcomeRepoMixin,
    BaseRepository,
):
    """Barcha ma'lumotlar bazasi amallarini o'zida birlashtirgan markaziy Repository."""

    pass


__all__ = ["Repository", "Campaign", "Channel", "Course", "BaseRepository"]
