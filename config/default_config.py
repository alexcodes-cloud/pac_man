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
            "width": 16,
            "height": 8,
            "seed": 0,
            "time_limit": 90,
            "pacgums": -1
        },
        {
            "level": 2,
            "width": 18,
            "height": 10,
            "seed": 123,
            "time_limit": 100,
            "pacgums": -1
        },
        {
            "level": 3,
            "width": 20,
            "height": 12,
            "seed": 256,
            "time_limit": 110,
            "pacgums": -1
        },
        {
            "level": 4,
            "width": 22,
            "height": 14,
            "seed": 789,
            "time_limit": 120,
            "pacgums": -1
        },
        {
            "level": 5,
            "width": 24,
            "height": 16,
            "seed": 1024,
            "time_limit": 130,
            "pacgums": -1
        },
        {
            "level": 6,
            "width": 26,
            "height": 18,
            "seed": 2048,
            "time_limit": 140,
            "pacgums": -1
        },
        {
            "level": 7,
            "width": 27,
            "height": 19,
            "seed": 4096,
            "time_limit": 150,
            "pacgums": -1
        },
        {
            "level": 8,
            "width": 28,
            "height": 20,
            "seed": 8192,
            "time_limit": 160,
            "pacgums": -1
        },
        {
            "level": 9,
            "width": 29,
            "height": 21,
            "seed": 16384,
            "time_limit": 170,
            "pacgums": -1
        },
        {
            "level": 10,
            "width": 30,
            "height": 22,
            "seed": 32768,
            "time_limit": 180,
            "pacgums": -1
        }
    ]
}
