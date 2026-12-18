from dataclasses import dataclass
from enum import Enum, auto


class GameEventType(Enum):
    GAME_OVER = auto()
    HIT = auto()
    NEXT_LEVEL = auto()
    EAT_GHOST = auto()


@dataclass
class GameEvent:
    event_type: GameEventType
    message: str = ""
    color: str = ""
    score: int = 1337
