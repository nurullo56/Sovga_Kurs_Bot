import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

from bot.constants import MAX_CHANNELS, MIN_CHANNELS, REMIND_BEFORE_DAYS, TZ

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True, slots=True)
class Config:
    token: str
    admin_ids: frozenset[int]
    db_path: str
    mini_app_url: str = ""
    verify_app_url: str = ""


def load_config() -> Config:
    env_file = PROJECT_ROOT / ".env"
    load_dotenv(env_file if env_file.exists() else None)
    db_path = os.getenv("DB_PATH", "bot.db")
    if not os.path.isabs(db_path):
        db_path = str(PROJECT_ROOT / db_path)

    mini_app_url = os.getenv("MINI_APP_URL", "").strip()
    verify_app_url = os.getenv("VERIFY_APP_URL", "").strip()
    if not verify_app_url and mini_app_url:
        base = (
            mini_app_url.rsplit("/", 1)[0]
            if mini_app_url.endswith(".html")
            else mini_app_url.rstrip("/")
        )
        verify_app_url = f"{base}/verify.html"

    return Config(
        token=os.environ["BOT_TOKEN"],
        admin_ids=frozenset(int(x) for x in os.environ["ADMIN_IDS"].split(",")),
        db_path=db_path,
        mini_app_url=mini_app_url,
        verify_app_url=verify_app_url,
    )
