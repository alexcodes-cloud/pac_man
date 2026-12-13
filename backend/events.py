from dataclasses import dataclass
from enum import Enum, auto


class GameEventType(Enum):
    GAME_OVER = auto()
    HIT = auto()
    TIME_OVER = auto()
    NEXT_LEVEL = auto()
    WON = auto()


@dataclass
class GameEvent:
    event_type: GameEventType
    message: str = ""
    color: str = ""