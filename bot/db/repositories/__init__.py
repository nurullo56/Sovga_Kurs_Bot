from bot.db.models import Campaign, Channel, Course
from bot.db.repositories.admins_repo import AdminsRepoMixin
from bot.db.repositories.base_repo import BaseRepository
from bot.db.repositories.campaigns_repo import CampaignsRepoMixin
from bot.db.repositories.channels_repo import ChannelsRepoMixin
from bot.db.repositories.courses_repo import CoursesRepoMixin
from bot.db.repositories.reminders_repo import RemindersRepoMixin
from bot.db.repositories.stats_repo import StatsRepoMixin
from bot.db.repositories.users_repo import UsersRepoMixin
from bot.db.repositories.welcome_repo import WelcomeRepoMixin


class Repository(
    UsersRepoMixin,
    CampaignsRepoMixin,
    CoursesRepoMixin,
    ChannelsRepoMixin,
    AdminsRepoMixin,
    RemindersRepoMixin,
    StatsRepoMixin,
    WelcomeRepoMixin,
    BaseRepository,
):
    """Barcha ma'lumotlar bazasi amallarini o'zida birlashtirgan markaziy Repository."""

    pass


__all__ = ["Repository", "Campaign", "Channel", "Course", "BaseRepository"]
