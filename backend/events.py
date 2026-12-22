from dataclasses import dataclass
from enum import Enum, auto


class GameEventType(Enum):
    """a class used to define some events

    Attributes:
        GAME_OVER: The game has ended, either by losing all lives or by
            completing every level
        HIT: Pac-Man was touched by a non scared ghost and lost a heart,
            without triggering game over
        NEXT_LEVEL: All pac-gums were collected and the game has advanced
            to the next level
        EAT_GHOST: Pac-Man touched a scared ghost and ate it
    """
    GAME_OVER = auto()
    HIT = auto()
    NEXT_LEVEL = auto()
    EAT_GHOST = auto()


@dataclass
class GameEvent:
    """A class used to define some event emitted by the game

    Attributes:
        event_type: The kind of event that occurred on this frame
        message: used to display the message for the name screen
        color: color for ``message``, (ex: "#FFFFFF")
        score: The player score at the time the event occurred
    """
    event_type: GameEventType
    message: str = ""
    color: str = ""
    score: int = 1337
