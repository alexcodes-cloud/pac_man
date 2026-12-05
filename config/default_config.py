from typing import Any

default_values: dict[str, Any] = {
    "highscore_filename": "highscores.json",
    "player": {
        "hearts": 3
    },
    "score": {
        "pacgum": 10,
        "super_pacgum": 50,
        "ghost": 200
    },
    "levels": [
        {
            "level": 1,
            "width": 20,
            "height": 20,
            "seed": 42,
            "time_limit": 90,
            "pacgums": 42
        },
        {
            "level": 2,
            "width": 22,
            "height": 22,
            "seed": 123,
            "time_limit": 100,
            "pacgums": 50
        },
        {
            "level": 3,
            "width": 24,
            "height": 24,
            "seed": 256,
            "time_limit": 110,
            "pacgums": 60
        },
        {
            "level": 4,
            "width": 26,
            "height": 26,
            "seed": 789,
            "time_limit": 120,
            "pacgums": 70
        },
        {
            "level": 5,
            "width": 28,
            "height": 28,
            "seed": 1024,
            "time_limit": 130,
            "pacgums": 80
        },
        {
            "level": 6,
            "width": 30,
            "height": 30,
            "seed": 2048,
            "time_limit": 140,
            "pacgums": 90
        },
        {
            "level": 7,
            "width": 32,
            "height": 32,
            "seed": 4096,
            "time_limit": 150,
            "pacgums": 100
        },
        {
            "level": 8,
            "width": 34,
            "height": 34,
            "seed": 8192,
            "time_limit": 160,
            "pacgums": 110
        },
        {
            "level": 9,
            "width": 36,
            "height": 36,
            "seed": 16384,
            "time_limit": 170,
            "pacgums": 120
        },
        {
            "level": 10,
            "width": 40,
            "height": 40,
            "seed": 32768,
            "time_limit": 180,
            "pacgums": 140
        }
    ]
}
