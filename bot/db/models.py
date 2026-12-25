from dataclasses import dataclass
from time import time


@dataclass(frozen=True, slots=True)
class Campaign:
    id: int
    starts_at: int
    ends_at: int

    @property
    def is_running(self) -> bool:
        return self.starts_at <= time() < self.ends_at


@dataclass(frozen=True, slots=True)
class Course:
    id: int
    title: str
    required_refs: int
    chat_id: int


@dataclass(frozen=True, slots=True)
class Channel:
    chat_id: int
    title: str
    invite_link: str
