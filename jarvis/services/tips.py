from __future__ import annotations

from datetime import date

MOTIVATION_TIPS = [
    "Momentum beats motivation. Do one tiny action now.",
    "Progress is a stack of boring reps done consistently.",
    "Don't wait for confidence—build it by shipping.",
    "Your future self is built by today's smallest promise kept.",
]

HEALTH_TIPS = [
    "Drink a glass of water before your first deep-work block.",
    "Every 45 minutes, stand up and move for 2 minutes.",
    "Keep shoulders relaxed and screen at eye level to reduce strain.",
    "Take five slow breaths before context-switching.",
]


def pick_daily_tip(options: list[str]) -> str:
    index = date.today().toordinal() % len(options)
    return options[index]
