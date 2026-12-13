Yassin: 
    - Fix the touch with ghosts
    - method of Game Resete
    - COnfig Verefication (full maze pucgums, width > height)
    ### Eaxample:
    {
        from dataclasses import dataclass
        from enum import Enum, auto


        class GameEventType(Enum):
            GAME_OVER = auto()
            HIT = auto()
            TIME_OVER = auto()
            NEXT_LEVEL = auto()
            NONE = auto()


        @dataclass
        class GameEvent:
            type: GameEventType
            message: str = ""
            lives: int = 0
            ghost: object | None = None
            level: int | None = None
    }

Brahim:
    - Build Name Window
    - manage the state Name Window base on what recieved from the state backend
    - edit on the menu make simple
    - edit the characters size
    - fix the start image of the pac-man